from unittest.mock import Mock, call

import pytest
import requests

from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.ApiClient import ApiClient


@pytest.mark.parametrize("body", [None, "text|with|pipes", 42, 18.5, True])
def test_response_round_trip(body):
    response = OperationResponse(OperationResponse.SUCCEED, body)

    parsed = OperationResponse.from_string(response.to_result_string())

    assert parsed.code == response.code
    assert type(parsed.body) is type(body)
    assert parsed.body == body


def test_nested_response_and_message():
    inner = OperationResponse(OperationResponse.UNDEFINED_ERROR, "error")
    response = OperationResponse(OperationResponse.INCORRECT_RESPONSE, inner)

    parsed = OperationResponse.from_string(response.to_result_string())

    assert isinstance(parsed.body, OperationResponse)
    assert parsed.body.code == inner.code
    assert parsed.body.body == "error"
    assert str(parsed) == "INCORRECT RESPONCE[UNDEFINED ERROR[error]]"


@pytest.mark.parametrize("text", ["-1", "0|1", "0|9|unknown", "0|2|invalid!"])
def test_invalid_response_retains_original_text(text):
    parsed = OperationResponse.from_string(text)

    assert parsed.code == OperationResponse.UNDEFINED_ERROR
    assert parsed.body == text


def test_deposit_uses_timeout_and_default_tls_verification(monkeypatch):
    http_response = Mock(text="0")
    post = Mock(return_value=http_response)
    monkeypatch.setattr(requests, "post", post)
    api = ApiClient("https://bank.example")

    assert api.deposit("user", 12, 3.0).code == OperationResponse.SUCCEED
    post.assert_called_once_with(
        "https://bank.example/account/deposit",
        json={"login": "user", "session": 12, "amount": 3.0},
        timeout=5,
    )
    http_response.raise_for_status.assert_called_once_with()


def test_timeout_becomes_connection_error(monkeypatch):
    post = Mock(side_effect=requests.Timeout("time limit"))
    monkeypatch.setattr(requests, "post", post)
    api = ApiClient("https://bank.example")

    response = api.get_balance("user", 12)

    assert response.code == OperationResponse.CONNECTION_ERROR
    assert response.body == "time limit"


def test_ping_retries_on_connection_error(monkeypatch):
    connection = Mock()
    connection.__enter__ = Mock()
    connection.__exit__ = Mock(return_value=False)
    connect = Mock(side_effect=[OSError(), connection])
    monkeypatch.setattr("socket.create_connection", connect)
    api = ApiClient("http://localhost:7000")

    assert api.ping("localhost", 1) is True
    assert connect.call_args_list == [call(("localhost", 7000), timeout=2)] * 2
