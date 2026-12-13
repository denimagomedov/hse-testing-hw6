import os
import shutil
import socket
import time
from pathlib import Path
from subprocess import PIPE, STDOUT, Popen, TimeoutExpired
from uuid import uuid4

import pytest

from ru.hse.client.Client import Client


def _wait_server(process: Popen, log_path: Path) -> None:
    deadline = time.monotonic() + 12
    while time.monotonic() < deadline and process.poll() is None:
        if "Enter stop to stop a server:" in log_path.read_text():
            return
        time.sleep(0.1)
    raise RuntimeError(f"Server did not start:\n{log_path.read_text()}")


@pytest.fixture(scope="module")
def server_url(tmp_path_factory):
    external_url = os.getenv("SERVER_URL")
    if external_url:
        yield external_url
        return

    java = shutil.which("java")
    if java is None:
        raise RuntimeError("Java is required to run the system tests")
    jar_path = Path(__file__).resolve().parents[4] / "server" / "HomeTask04Java.jar"
    server_dir = tmp_path_factory.mktemp("server")
    log_path = server_dir / "server.log"
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        port = listener.getsockname()[1]

    with log_path.open("w") as log, Popen(
        [java, "-jar", str(jar_path), str(port)],
        cwd=server_dir,
        stdin=PIPE,
        stdout=log,
        stderr=STDOUT,
        text=True,
    ) as process:
        try:
            _wait_server(process, log_path)
            yield f"http://127.0.0.1:{port}"
        finally:
            try:
                process.communicate("stop\n", timeout=5)
            except TimeoutExpired:
                process.kill()
                process.communicate()


@pytest.fixture
def client(server_url):
    return Client(server_url, None)


class TestServerClientSystem:
    def test_client_register_success(self, client):
        account = client.register(f"registration_{uuid4().hex}", "somePassword")
        assert account is not None
        assert account.active_session is not None
        assert client.logout(account)

    def test_client_login_success(self, client):
        login = f"relogin_{uuid4().hex}"
        account = client.register(login, "somePassword")
        assert account is not None
        assert client.logout(account)

        account = client.login(login, "somePassword")
        assert account is not None
        assert account.active_session is not None
        assert client.logout(account)

    def test_client_deposit_and_withdraw(self, client):
        account = client.register(f"balance_{uuid4().hex}", "somePassword")

        assert account is not None
        assert client.get_balance(account) == 0.0
        assert client.deposit(account, 100.0) == 100.0
        assert client.withdraw(account, 35.0) == 65.0
        assert client.get_balance(account) == 65.0
        assert client.logout(account)
