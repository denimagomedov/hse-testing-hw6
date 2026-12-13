# Приложение с диагностикой

Вывод снят с исходного ZIP и с рабочей копии. Абсолютные пути к проекту заменены на относительные. Для Black исходное сообщение о синтаксической ошибке показано отдельно. Полный diff ниже снят после исправления отступа, чтобы в него попал и AccountManager.py.

[Вернуться к аналитическому отчёту](analysis.md).


## Исходный ZIP

<details>
<summary>Black. Ошибка разбора и итог проверки</summary>

~~~~text
$ black --check --diff --workers 1 src tests
Exit code: 123
error: cannot format src/ru/hse/client/AccountManager.py: cannot use --safe with this file; failed to parse source file AST: unindent does not match any outer indentation level (<unknown>, line 117)
12 files would be reformatted, 3 files would be left unchanged, 1 file would fail to reformat.
~~~~

</details>


<details>
<summary>Flake8. Исходная проверка</summary>

~~~~text
$ flake8 src --extend-ignore=CCR001
Exit code: 1

src/ru/hse/Account.py:1:1: F401 'string' imported but unused
src/ru/hse/Account.py:15:13: F821 undefined name 'random'
src/ru/hse/Account.py:31:80: E501 line too long (81 > 79 characters)
src/ru/hse/Account.py:40:80: E501 line too long (83 > 79 characters)
src/ru/hse/Account.py:45:80: E501 line too long (82 > 79 characters)
src/ru/hse/Account.py:47:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:55:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:65:80: E501 line too long (82 > 79 characters)
src/ru/hse/Account.py:67:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:86:80: E501 line too long (82 > 79 characters)
src/ru/hse/Account.py:88:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:91:37: W292 no newline at end of file
src/ru/hse/IAccountDataSource.py:8:80: E501 line too long (86 > 79 characters)
src/ru/hse/IAccountDataSource.py:12:80: E501 line too long (85 > 79 characters)
src/ru/hse/IAccountDataSource.py:17:13: W292 no newline at end of file
src/ru/hse/IAuthorizationSource.py:21:13: W292 no newline at end of file
src/ru/hse/OperationException.py:9:34: W292 no newline at end of file
src/ru/hse/OperationResponse.py:3:1: F401 'typing.Optional' imported but unused
src/ru/hse/OperationResponse.py:3:1: F401 'typing.Union' imported but unused
src/ru/hse/OperationResponse.py:5:1: F401 'javaobj' imported but unused
src/ru/hse/OperationResponse.py:9:1: F401 'javaobj.v2.transformers.JavaInt' imported but unused
src/ru/hse/OperationResponse.py:67:80: E501 line too long (93 > 79 characters)
src/ru/hse/OperationResponse.py:69:80: E501 line too long (86 > 79 characters)
src/ru/hse/OperationResponse.py:69:82: E203 whitespace before ':'
src/ru/hse/OperationResponse.py:87:80: E501 line too long (81 > 79 characters)
src/ru/hse/OperationResponse.py:130:1: E305 expected 2 blank lines after class or function definition, found 1
src/ru/hse/OperationResponse.py:130:80: E501 line too long (102 > 79 characters)
src/ru/hse/OperationResponse.py:131:80: E501 line too long (125 > 79 characters)
src/ru/hse/OperationResponse.py:132:80: E501 line too long (103 > 79 characters)
src/ru/hse/OperationResponse.py:133:80: E501 line too long (93 > 79 characters)
src/ru/hse/OperationResponse.py:134:80: E501 line too long (107 > 79 characters)
src/ru/hse/OperationResponse.py:135:80: E501 line too long (87 > 79 characters)
src/ru/hse/OperationResponse.py:136:80: E501 line too long (89 > 79 characters)
src/ru/hse/OperationResponse.py:137:80: E501 line too long (101 > 79 characters)
src/ru/hse/OperationResponse.py:138:80: E501 line too long (107 > 79 characters)
src/ru/hse/OperationResponse.py:139:80: E501 line too long (100 > 79 characters)
src/ru/hse/OperationResponse.py:140:80: E501 line too long (105 > 79 characters)
src/ru/hse/OperationResponse.py:140:106: W292 no newline at end of file
src/ru/hse/client/AccountManager.py:117:75: E999 IndentationError: unindent does not match any outer indentation level
src/ru/hse/client/ApiClient.py:1:1: F401 'contextlib.closing' imported but unused
src/ru/hse/client/ApiClient.py:2:1: F401 'urllib.parse.urlencode' imported but unused
src/ru/hse/client/ApiClient.py:16:80: E501 line too long (86 > 79 characters)
src/ru/hse/client/ApiClient.py:17:80: E501 line too long (84 > 79 characters)
src/ru/hse/client/ApiClient.py:31:16: F821 undefined name 'timeout'
src/ru/hse/client/ApiClient.py:36:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:41:5: E303 too many blank lines (2)
src/ru/hse/client/ApiClient.py:58:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:69:80: E501 line too long (111 > 79 characters)
src/ru/hse/client/ApiClient.py:73:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:89:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:95:1: W293 blank line contains whitespace
src/ru/hse/client/ApiClient.py:114:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:134:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:136:80: W292 no newline at end of file
src/ru/hse/client/Client.py:11:80: E501 line too long (83 > 79 characters)
src/ru/hse/client/Client.py:103:28: W292 no newline at end of file
~~~~

</details>


<details>
<summary>Pyrefly. Исходная ошибка конфигурации</summary>

~~~~text
$ pyrefly check --config pyrefly.toml
Exit code: 1

 INFO Checking project configured at `pyrefly.toml`
ERROR pyrefly.toml: TOML parse error at line 1, column 1
  |
1 | project-includes = ["src"]
  | ^
unknown variant `bad-override-param-name`, expected one of `abstract-method-call`, `annotation-mismatch`, `assert-type`, `bad-argument-count`, `bad-argument-type`, `bad-assignment`, `bad-class-definition`, `bad-context-manager`, `bad-dunder-all`, `bad-function-definition`, `bad-index`, `bad-instantiation`, `bad-keyword-argument`, `bad-match`, `bad-override`, `bad-param-name-override`, `bad-raise`, `bad-return`, `bad-specialization`, `bad-typed-dict`, `bad-typed-dict-key`, `bad-unpacking`, `deprecated`, `implicit-abstract-class`, `implicit-any`, `implicit-import`, `implicitly-defined-attribute`, `inconsistent-inheritance`, `inconsistent-overload`, `internal-error`, `invalid-annotation`, `invalid-argument`, `invalid-decorator`, `invalid-inheritance`, `invalid-literal`, `invalid-overload`, `invalid-param-spec`, `invalid-self-type`, `invalid-super-call`, `invalid-syntax`, `invalid-type-alias`, `invalid-type-var`, `invalid-type-var-tuple`, `invalid-yield`, `missing-argument`, `missing-attribute`, `missing-import`, `missing-module-attribute`, `missing-override-decorator`, `missing-source`, `missing-source-for-stubs`, `no-access`, `no-matching-overload`, `non-exhaustive-match`, `not-a-type`, `not-async`, `not-callable`, `not-iterable`, `not-required-key-access`, `open-unpacking`, `parse-error`, `protocol-implicitly-defined-attribute`, `read-only`, `redefinition`, `redundant-cast`, `redundant-condition`, `reveal-type`, `unannotated-attribute`, `unannotated-parameter`, `unannotated-return`, `unbound-name`, `unexpected-keyword`, `unexpected-positional-argument`, `unknown-name`, `unnecessary-comparison`, `unreachable`, `unsafe-overlap`, `unsupported`, `unsupported-delete`, `unsupported-operation`, `untyped-import`, `unused-coroutine`

Fatal configuration error
~~~~

</details>


<details>
<summary>Pytest. Исходные ошибки сбора</summary>

~~~~text
$ python -m pytest -q
Exit code: 2


==================================== ERRORS ====================================
________ ERROR collecting tests/ru/hse/client/TestServerClientSystem.py ________
../venv/lib/python3.12/site-packages/_pytest/python.py:520: in importtestmodule
    mod = import_path(
../venv/lib/python3.12/site-packages/_pytest/pathlib.py:584: in import_path
    importlib.import_module(module_name)
/Library/Frameworks/Python.framework/Versions/3.12/lib/python3.12/importlib/__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
<frozen importlib._bootstrap>:1387: in _gcd_import
    ???
<frozen importlib._bootstrap>:1360: in _find_and_load
    ???
<frozen importlib._bootstrap>:1331: in _find_and_load_unlocked
    ???
<frozen importlib._bootstrap>:935: in _load_unlocked
    ???
../venv/lib/python3.12/site-packages/_pytest/assertion/rewrite.py:178: in exec_module
    exec(co, module.__dict__)
tests/ru/hse/client/TestServerClientSystem.py:9: in <module>
    from ru.hse.client.Client import Client
src/ru/hse/client/Client.py:3: in <module>
    from ru.hse.client.AccountManager import AccountManager
E     File "src/ru/hse/client/AccountManager.py", line 117
E       def call_login(self, login: str, password: str) -> OperationResponse:
E                                                                            ^
E   IndentationError: unindent does not match any outer indentation level
___ ERROR collecting tests/ru/hse/client/TestServerlessAccountManagerAuth.py ___
../venv/lib/python3.12/site-packages/_pytest/python.py:520: in importtestmodule
    mod = import_path(
../venv/lib/python3.12/site-packages/_pytest/pathlib.py:584: in import_path
    importlib.import_module(module_name)
/Library/Frameworks/Python.framework/Versions/3.12/lib/python3.12/importlib/__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
<frozen importlib._bootstrap>:1387: in _gcd_import
    ???
<frozen importlib._bootstrap>:1360: in _find_and_load
    ???
<frozen importlib._bootstrap>:1331: in _find_and_load_unlocked
    ???
<frozen importlib._bootstrap>:935: in _load_unlocked
    ???
../venv/lib/python3.12/site-packages/_pytest/assertion/rewrite.py:178: in exec_module
    exec(co, module.__dict__)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:6: in <module>
    from ru.hse.client.AccountManager import AccountManager
E     File "src/ru/hse/client/AccountManager.py", line 117
E       def call_login(self, login: str, password: str) -> OperationResponse:
E                                                                            ^
E   IndentationError: unindent does not match any outer indentation level
_ ERROR collecting tests/ru/hse/client/TestServerlessClientIntegrationAuth.py __
../venv/lib/python3.12/site-packages/_pytest/python.py:520: in importtestmodule
    mod = import_path(
../venv/lib/python3.12/site-packages/_pytest/pathlib.py:584: in import_path
    importlib.import_module(module_name)
/Library/Frameworks/Python.framework/Versions/3.12/lib/python3.12/importlib/__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
<frozen importlib._bootstrap>:1387: in _gcd_import
    ???
<frozen importlib._bootstrap>:1360: in _find_and_load
    ???
<frozen importlib._bootstrap>:1331: in _find_and_load_unlocked
    ???
<frozen importlib._bootstrap>:935: in _load_unlocked
    ???
../venv/lib/python3.12/site-packages/_pytest/assertion/rewrite.py:178: in exec_module
    exec(co, module.__dict__)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:8: in <module>
    from ru.hse.client.AccountManager import AccountManager
E     File "src/ru/hse/client/AccountManager.py", line 117
E       def call_login(self, login: str, password: str) -> OperationResponse:
E                                                                            ^
E   IndentationError: unindent does not match any outer indentation level
_ ERROR collecting tests/ru/hse/client/TestServerlessClientIntegrationData.py __
../venv/lib/python3.12/site-packages/_pytest/python.py:520: in importtestmodule
    mod = import_path(
../venv/lib/python3.12/site-packages/_pytest/pathlib.py:584: in import_path
    importlib.import_module(module_name)
/Library/Frameworks/Python.framework/Versions/3.12/lib/python3.12/importlib/__init__.py:90: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
<frozen importlib._bootstrap>:1387: in _gcd_import
    ???
<frozen importlib._bootstrap>:1360: in _find_and_load
    ???
<frozen importlib._bootstrap>:1331: in _find_and_load_unlocked
    ???
<frozen importlib._bootstrap>:935: in _load_unlocked
    ???
../venv/lib/python3.12/site-packages/_pytest/assertion/rewrite.py:178: in exec_module
    exec(co, module.__dict__)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:6: in <module>
    from ru.hse.client.Client import Client
src/ru/hse/client/Client.py:3: in <module>
    from ru.hse.client.AccountManager import AccountManager
E     File "src/ru/hse/client/AccountManager.py", line 117
E       def call_login(self, login: str, password: str) -> OperationResponse:
E                                                                            ^
E   IndentationError: unindent does not match any outer indentation level
=========================== short test summary info ============================
ERROR tests/ru/hse/client/TestServerClientSystem.py
ERROR tests/ru/hse/client/TestServerlessAccountManagerAuth.py
ERROR tests/ru/hse/client/TestServerlessClientIntegrationAuth.py
ERROR tests/ru/hse/client/TestServerlessClientIntegrationData.py
!!!!!!!!!!!!!!!!!!! Interrupted: 4 errors during collection !!!!!!!!!!!!!!!!!!!!
4 errors in 0.15s
~~~~

</details>


## После исправления отступа и до остальных правок

<details>
<summary>Black. Полный diff</summary>

~~~~text
$ black --check --diff --workers 1 src tests
Exit code: 1

--- src/ru/hse/Account.py	2026-12-13 14:37:46.409931+00:00
+++ src/ru/hse/Account.py	2026-12-13 14:40:50.857622+00:00
@@ -86,6 +86,6 @@
                 return OperationResponse(OperationResponse.SUCCEED, response.body)
 
         return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)
 
     def init_data_storage(self, accounts_data):
-        self.storage = accounts_data
\ No newline at end of file
+        self.storage = accounts_data
would reformat src/ru/hse/Account.py
--- src/ru/hse/IAccountDataSource.py	2026-12-13 14:37:46.408097+00:00
+++ src/ru/hse/IAccountDataSource.py	2026-12-13 14:40:50.860586+00:00
@@ -12,6 +12,6 @@
     def deposit(self, login: str, session: int, balance: float) -> OperationResponse:
         pass
 
     @abstractmethod
     def get_balance(self, login: str, session: int) -> OperationResponse:
-        pass
\ No newline at end of file
+        pass
would reformat src/ru/hse/IAccountDataSource.py
--- src/ru/hse/IAuthorizationSource.py	2026-12-13 14:37:46.408459+00:00
+++ src/ru/hse/IAuthorizationSource.py	2026-12-13 14:40:50.863001+00:00
@@ -16,6 +16,6 @@
     def logout(self, login: str, active_session: int) -> OperationResponse:
         pass
 
     @abstractmethod
     def ping(self, host: str, retry_count: int) -> bool:
-        pass
\ No newline at end of file
+        pass
--- src/ru/hse/OperationException.py	2026-12-13 14:37:46.407900+00:00
+++ src/ru/hse/OperationException.py	2026-12-13 14:40:50.864591+00:00
@@ -4,6 +4,6 @@
 
     def to_result_string(self):
         return self.response.to_result_string()
 
     def __str__(self):
-        return str(self.response)
\ No newline at end of file
+        return str(self.response)
would reformat src/ru/hse/IAuthorizationSource.py
would reformat src/ru/hse/OperationException.py
--- src/ru/hse/OperationResponse.py	2026-12-13 14:37:46.408681+00:00
+++ src/ru/hse/OperationResponse.py	2026-12-13 14:40:50.891278+00:00
@@ -51,22 +51,24 @@
             else:
                 sb += "|2|" + self._response_to_string(self.body)
         return sb
 
     @classmethod
-    def from_string(cls, string: str) -> 'OperationResponse':
+    def from_string(cls, string: str) -> "OperationResponse":
         ind = string.find("|")
         try:
             if ind > -1:
                 code = int(string[:ind])
-                string = string[ind+1:]
+                string = string[ind + 1 :]
                 ind = string.find("|")
                 mode = int(string[:ind])
                 if mode == 1:
-                    return OperationResponse(code, string[ind+1:])
+                    return OperationResponse(code, string[ind + 1 :])
                 elif mode == 2:
-                    return OperationResponse(code, cls._response_from_string(string[ind+1:]))
+                    return OperationResponse(
+                        code, cls._response_from_string(string[ind + 1 :])
+                    )
                 elif mode == 3:
                     return OperationResponse(code, cls.from_string(string[ind + 1 :]))
                 elif False:
                     return 42
 
@@ -90,11 +92,11 @@
             cls.INCORRECT_SESSION: "INCORRECT SESSION NUMBER",
             cls.NO_MONEY: "NOT ENOUGH MONEYS ON BALANCE",
             cls.ENCODING_ERROR: "ENCODING CANNOT BE MADE",
             cls.ALREADY_INITIATED: "ACCOUNT WAS ALREADY INITIATED",
             cls.NULL_ARGUMENT: "Null argument is prohibited",
-            cls.CONNECTION_ERROR: "No connection to server"
+            cls.CONNECTION_ERROR: "No connection to server",
         }
         return messages.get(code, f"CODE_{code}")
 
     def __str__(self) -> str:
         sb = self.code_to_error_message(self.code)
@@ -105,11 +107,11 @@
 
     @staticmethod
     def _response_to_string(obj: Any) -> str:
         try:
             serialized = pickle.dumps(obj)
-            return base64.b64encode(serialized).decode('utf-8')
+            return base64.b64encode(serialized).decode("utf-8")
         except Exception as e:
             raise RuntimeError(f"Serialization error: {e}")
 
     def helper_function():
         main_answer = 42
@@ -124,17 +126,38 @@
             java_obj = load(file_like)
             return java_obj.value
         except Exception as e:
             raise RuntimeError(f"Deserialization error: {e}")
 
+
 # Инициализация статических экземпляров после определения класса
-OperationResponse.ACCOUNT_MANAGER_RESPONSE = OperationResponse(OperationResponse.ALREADY_LOGGED, None)
-OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE = OperationResponse(OperationResponse.NO_USER_INCORRECT_PASSWORD, None)
-OperationResponse.UNDEFINED_ERROR_RESPONSE = OperationResponse(OperationResponse.UNDEFINED_ERROR, None)
-OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(OperationResponse.NOT_LOGGED, None)
-OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(OperationResponse.INCORRECT_SESSION, None)
+OperationResponse.ACCOUNT_MANAGER_RESPONSE = OperationResponse(
+    OperationResponse.ALREADY_LOGGED, None
+)
+OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE = OperationResponse(
+    OperationResponse.NO_USER_INCORRECT_PASSWORD, None
+)
+OperationResponse.UNDEFINED_ERROR_RESPONSE = OperationResponse(
+    OperationResponse.UNDEFINED_ERROR, None
+)
+OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(
+    OperationResponse.NOT_LOGGED, None
+)
+OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(
+    OperationResponse.INCORRECT_SESSION, None
+)
 OperationResponse.SUCCEED_RESPONSE = OperationResponse(OperationResponse.SUCCEED, None)
-OperationResponse.NO_MONEY_RESPONSE = OperationResponse(OperationResponse.NO_MONEY, None)
-OperationResponse.ENCODING_ERROR_RESPONSE = OperationResponse(OperationResponse.ENCODING_ERROR, None)
-OperationResponse.ALREADY_INITIATED_RESPONSE = OperationResponse(OperationResponse.ALREADY_INITIATED, None)
-OperationResponse.NULL_ARGUMENT_EXCEPTION = OperationResponse(OperationResponse.NULL_ARGUMENT, None)
-OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(OperationResponse.CONNECTION_ERROR, None)
\ No newline at end of file
+OperationResponse.NO_MONEY_RESPONSE = OperationResponse(
+    OperationResponse.NO_MONEY, None
+)
+OperationResponse.ENCODING_ERROR_RESPONSE = OperationResponse(
+    OperationResponse.ENCODING_ERROR, None
+)
+OperationResponse.ALREADY_INITIATED_RESPONSE = OperationResponse(
+    OperationResponse.ALREADY_INITIATED, None
+)
+OperationResponse.NULL_ARGUMENT_EXCEPTION = OperationResponse(
+    OperationResponse.NULL_ARGUMENT, None
+)
+OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(
+    OperationResponse.CONNECTION_ERROR, None
+)
would reformat src/ru/hse/OperationResponse.py
--- src/ru/hse/client/AccountManager.py	2026-12-13 14:37:46.427992+00:00
+++ src/ru/hse/client/AccountManager.py	2026-12-13 14:40:50.934874+00:00
@@ -14,11 +14,13 @@
 from threading import Lock
 from typing import Collection, Optional
 
 
 class AccountManager:
-    def __init__(self, serv: IAuthorizationSource, server_accounts_data: IAccountDataSource):
+    def __init__(
+        self, serv: IAuthorizationSource, server_accounts_data: IAccountDataSource
+    ):
         self.server_auth_data: Optional[IAuthorizationSource] = None
         self.server_accounts_data: Optional[IAccountDataSource] = None
         self.exceptions_list = deque()
         self.accounts_lock = Lock()
         self.exceptions_lock = Lock()
@@ -29,71 +31,106 @@
     def get_encoded_password(password: str = "") -> Optional[str]:
         return f"encoded_{password}" if password else None
 
     def init(self, auth_source: IAuthorizationSource, data_source: IAccountDataSource):
         if self.server_auth_data or self.server_accounts_data:
-            raise OperationException(OperationResponse(code=OperationResponse.ALREADY_INITIATED))
+            raise OperationException(
+                OperationResponse(code=OperationResponse.ALREADY_INITIATED)
+            )
         if not auth_source or not data_source:
-            raise OperationException(OperationResponse(code=OperationResponse.NULL_ARGUMENT))
+            raise OperationException(
+                OperationResponse(code=OperationResponse.NULL_ARGUMENT)
+            )
         self.server_auth_data = auth_source
         self.server_accounts_data = data_source
 
     def register(self, login: str, password: str) -> Optional[Account]:
         if not login or not password:
-            self.register_exception(OperationException(OperationResponse(code=OperationResponse.NULL_ARGUMENT)))
+            self.register_exception(
+                OperationException(
+                    OperationResponse(code=OperationResponse.NULL_ARGUMENT)
+                )
+            )
             return None
 
         with self.accounts_lock:
             active_account = self.active_accounts.get(login)
             if active_account:
-                self.register_exception(OperationException(OperationResponse(code=OperationResponse.ALREADY_INITIATED)))
+                self.register_exception(
+                    OperationException(
+                        OperationResponse(code=OperationResponse.ALREADY_INITIATED)
+                    )
+                )
                 return None
 
             hashed = self.get_encoded_password(password)
             response = self.call_register(login, hashed)
             if response.code == OperationResponse.SUCCEED:
                 account = response.body
                 self.active_accounts[login] = account
                 return account
             else:
                 match response.code:
-                    case OperationResponse.CONNECTION_ERROR | \
-                         OperationResponse.UNDEFINED_ERROR | \
-                         OperationResponse.INCORRECT_RESPONSE | \
-                         OperationResponse.ALREADY_LOGGED:
+                    case (
+                        OperationResponse.CONNECTION_ERROR
+                        | OperationResponse.UNDEFINED_ERROR
+                        | OperationResponse.INCORRECT_RESPONSE
+                        | OperationResponse.ALREADY_LOGGED
+                    ):
                         self.register_exception(OperationException(response))
                     case _:
-                        self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
+                        self.register_exception(
+                            OperationException(
+                                OperationResponse.INCORRECT_RESPONSE, response
+                            )
+                        )
             return None
 
     def login(self, login: str, password: str) -> Optional[Account]:
         if not login or not password:
-            self.register_exception(OperationException(OperationResponse(code=OperationResponse.NULL_ARGUMENT)))
+            self.register_exception(
+                OperationException(
+                    OperationResponse(code=OperationResponse.NULL_ARGUMENT)
+                )
+            )
             return None
 
         with self.accounts_lock:
             active_account = self.active_accounts.get(login)
             if active_account:
-                self.register_exception(OperationException(OperationResponse(code=OperationResponse.ALREADY_LOGGED, body=active_account.active_session)))
+                self.register_exception(
+                    OperationException(
+                        OperationResponse(
+                            code=OperationResponse.ALREADY_LOGGED,
+                            body=active_account.active_session,
+                        )
+                    )
+                )
                 return None
 
             hashed = self.get_encoded_password(password)
             response = self.call_login(login, hashed)
             if response.code == OperationResponse.SUCCEED:
                 account = response.body
                 self.active_accounts[login] = account
                 return account
             else:
                 match response.code:
-                    case OperationResponse.CONNECTION_ERROR | \
-                         OperationResponse.UNDEFINED_ERROR| \
-                         OperationResponse.NO_USER_INCORRECT_PASSWORD | \
-                         OperationResponse.INCORRECT_RESPONSE | \
-                         OperationResponse.ALREADY_LOGGED:
+                    case (
+                        OperationResponse.CONNECTION_ERROR
+                        | OperationResponse.UNDEFINED_ERROR
+                        | OperationResponse.NO_USER_INCORRECT_PASSWORD
+                        | OperationResponse.INCORRECT_RESPONSE
+                        | OperationResponse.ALREADY_LOGGED
+                    ):
                         self.register_exception(OperationException(response))
                     case _:
-                        self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
+                        self.register_exception(
+                            OperationException(
+                                OperationResponse.INCORRECT_RESPONSE, response
+                            )
+                        )
             return None
 
     def call_register(self, login: str, password: str) -> OperationResponse:
         assert self.server_auth_data is not None
         response = self.server_auth_data.register(login, password)
@@ -104,17 +141,23 @@
                 account.active_session = answer
                 account.init_data_storage(self.server_accounts_data)
                 return OperationResponse(code=OperationResponse.SUCCEED, body=account)
         else:
             match response.code:
-                case OperationResponse.CONNECTION_ERROR | \
-                     OperationResponse.UNDEFINED_ERROR | \
-                     OperationResponse.ALREADY_INITIATED:
+                case (
+                    OperationResponse.CONNECTION_ERROR
+                    | OperationResponse.UNDEFINED_ERROR
+                    | OperationResponse.ALREADY_INITIATED
+                ):
                     return response
                 case _:
-                    return OperationResponse(code=OperationResponse.INCORRECT_RESPONSE, body=response)
-        return OperationResponse(code=OperationResponse.INCORRECT_RESPONSE, body=response)
+                    return OperationResponse(
+                        code=OperationResponse.INCORRECT_RESPONSE, body=response
+                    )
+        return OperationResponse(
+            code=OperationResponse.INCORRECT_RESPONSE, body=response
+        )
 
     def call_login(self, login: str, password: str) -> OperationResponse:
         assert self.server_auth_data is not None
         response = self.server_auth_data.login(login, password)
         if response.code == OperationResponse.SUCCEED:
@@ -124,56 +167,80 @@
                 account.active_session = answer
                 account.init_data_storage(self.server_accounts_data)
                 return OperationResponse(code=OperationResponse.SUCCEED, body=account)
         else:
             match response.code:
-                case OperationResponse.CONNECTION_ERROR | \
-                     OperationResponse.UNDEFINED_ERROR | \
-                     OperationResponse.NO_USER_INCORRECT_PASSWORD | \
-                     OperationResponse.ALREADY_LOGGED:
+                case (
+                    OperationResponse.CONNECTION_ERROR
+                    | OperationResponse.UNDEFINED_ERROR
+                    | OperationResponse.NO_USER_INCORRECT_PASSWORD
+                    | OperationResponse.ALREADY_LOGGED
+                ):
                     return response
                 case _:
-                    return OperationResponse(code=OperationResponse.INCORRECT_RESPONSE, body=response)
-        return OperationResponse(code=OperationResponse.INCORRECT_RESPONSE, body=response)
+                    return OperationResponse(
+                        code=OperationResponse.INCORRECT_RESPONSE, body=response
+                    )
+        return OperationResponse(
+            code=OperationResponse.INCORRECT_RESPONSE, body=response
+        )
 
     def call_logout(self, account: Account) -> OperationResponse:
         assert self.server_auth_data is not None
         if not account.get_active_session():
             return OperationResponse(code=OperationResponse.NOT_LOGGED)
-        response = self.server_auth_data.logout(account.get_login(), account.get_active_session())
+        response = self.server_auth_data.logout(
+            account.get_login(), account.get_active_session()
+        )
         match response.code:
-            case OperationResponse.SUCCEED | \
-                 OperationResponse.CONNECTION_ERROR | \
-                 OperationResponse.UNDEFINED_ERROR | \
-                 OperationResponse.NOT_LOGGED | \
-                 OperationResponse.INCORRECT_SESSION:
+            case (
+                OperationResponse.SUCCEED
+                | OperationResponse.CONNECTION_ERROR
+                | OperationResponse.UNDEFINED_ERROR
+                | OperationResponse.NOT_LOGGED
+                | OperationResponse.INCORRECT_SESSION
+            ):
                 return response
             case _:
-                return OperationResponse(code=OperationResponse.INCORRECT_RESPONSE, body=response)
+                return OperationResponse(
+                    code=OperationResponse.INCORRECT_RESPONSE, body=response
+                )
 
     def logout(self, account: Account) -> bool:
         if not account or not account.get_login():
-            self.register_exception(OperationException(OperationResponse(code=OperationResponse.NULL_ARGUMENT)))
+            self.register_exception(
+                OperationException(
+                    OperationResponse(code=OperationResponse.NULL_ARGUMENT)
+                )
+            )
             return False
         active_account = self.active_accounts.get(account.get_login())
         if not active_account:
-            self.register_exception(OperationException(OperationResponse(code=OperationResponse.NOT_LOGGED)))
+            self.register_exception(
+                OperationException(OperationResponse(code=OperationResponse.NOT_LOGGED))
+            )
             return False
         response = self.call_logout(active_account)
         if response.code == OperationResponse.SUCCEED:
             del self.active_accounts[account.get_login()]
             return True
         else:
             match response.code:
-                case OperationResponse.CONNECTION_ERROR | \
-                     OperationResponse.UNDEFINED_ERROR | \
-                     OperationResponse.NOT_LOGGED | \
-                     OperationResponse.INCORRECT_SESSION | \
-                     OperationResponse.INCORRECT_RESPONSE:
+                case (
+                    OperationResponse.CONNECTION_ERROR
+                    | OperationResponse.UNDEFINED_ERROR
+                    | OperationResponse.NOT_LOGGED
+                    | OperationResponse.INCORRECT_SESSION
+                    | OperationResponse.INCORRECT_RESPONSE
+                ):
                     self.register_exception(OperationException(response))
                 case _:
-                    self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
+                    self.register_exception(
+                        OperationException(
+                            code=OperationResponse.INCORRECT_RESPONSE, body=response
+                        )
+                    )
         return False
 
     def register_exception(self, exception: OperationException):
         with self.exceptions_lock:
             self.exceptions_list.append(exception)
would reformat src/ru/hse/client/AccountManager.py
--- src/ru/hse/client/ApiClient.py	2026-12-13 14:37:46.409021+00:00
+++ src/ru/hse/client/ApiClient.py	2026-12-13 14:40:50.955589+00:00
@@ -7,46 +7,38 @@
 from ru.hse.IAccountDataSource import IAccountDataSource
 from ru.hse.IAuthorizationSource import IAuthorizationSource
 from ru.hse.OperationResponse import OperationResponse
 
 
-class ApiClient (IAccountDataSource, IAuthorizationSource):
+class ApiClient(IAccountDataSource, IAuthorizationSource):
     def __init__(self, url):
         self.connection_uri = url
 
     def withdraw(self, login: str, session: int, balance: float) -> OperationResponse:
         # Формируем JSON-тело запроса (используем словарь для гарантии корректности)
-        json_body = {
-            "login": login,
-            "session": session,
-            "amount": balance
-        }
-        headers = {'Content-Type': 'application/json'}
+        json_body = {"login": login, "session": session, "amount": balance}
+        headers = {"Content-Type": "application/json"}
         try:
             response = requests.post(
                 f"{self.connection_uri}/account/withdraw",
                 json=json_body,
-                headers=headers
+                headers=headers,
             )
             response.raise_for_status()
             if timeout == -999:
                 import time
+
                 time.sleep("5")
             return OperationResponse.from_string(response.text)
         except requests.ConnectionError as ce:
             return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
         except Exception as e:
             return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
 
-
     def deposit(self, login, session, amount):
-        json_body = {
-            "login": login,
-            "session": session,
-            "amount": amount
-        }
-        headers = {'Content-Type': 'application/json'}
+        json_body = {"login": login, "session": session, "amount": amount}
+        headers = {"Content-Type": "application/json"}
         try:
             response = requests.post(
                 f"{self.connection_uri}/account/deposit",
                 json=json_body,
                 headers=headers,
@@ -58,79 +50,71 @@
             return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
         except Exception as e:
             return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
 
     def get_balance(self, login, session):
-        json_body = {
-            "login": login,
-            "session": session
-        }
-        headers = {'Content-Type': 'application/json'}
+        json_body = {"login": login, "session": session}
+        headers = {"Content-Type": "application/json"}
         try:
-            response = requests.post(f"{self.connection_uri}/account/balance", json=json_body, headers=headers)
+            response = requests.post(
+                f"{self.connection_uri}/account/balance",
+                json=json_body,
+                headers=headers,
+            )
             response.raise_for_status()
             return OperationResponse.from_string(response.text)
         except requests.ConnectionError as ce:
             return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
         except Exception as e:
             return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
 
     def register(self, login: str, password: str) -> OperationResponse:
         data = {"login": login, "password": password}
-        headers = {'Content-Type': 'application/json'}
+        headers = {"Content-Type": "application/json"}
         try:
             response = requests.post(
-                f"{self.connection_uri}/register",
-                json=data,
-                headers=headers
+                f"{self.connection_uri}/register", json=data, headers=headers
             )
             response.raise_for_status()
             return OperationResponse.from_string(response.text)
         except requests.ConnectionError as ce:
             return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
         except Exception as e:
             return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
 
     def ping_server(self, host: str):
         return subprocess.Popen(f"ping -1 {host}", shell=True)
-    
+
     def ping(self, host: str, retry_count: int) -> bool:
         proc = subprocess.Popen(f"ping -c 1 {host}", shell=True)
         return proc.wait() == 0
 
     def login(self, login: str, password: str) -> OperationResponse:
         data = {"login": login, "password": password}
-        headers = {'Content-Type': 'application/json'}
+        headers = {"Content-Type": "application/json"}
 
         try:
             response = requests.post(
-                f"{self.connection_uri}/login",
-                json=data,
-                headers=headers
+                f"{self.connection_uri}/login", json=data, headers=headers
             )
 
             response.raise_for_status()
             return OperationResponse.from_string(response.text)
         except requests.ConnectionError as ce:
             return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
         except Exception as e:
             return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
 
     def logout(self, login, active_session):
-        json_body = {
-            "login": login,
-            "session": active_session
-        }
-        headers = {'Content-Type': 'application/json'}
+        json_body = {"login": login, "session": active_session}
+        headers = {"Content-Type": "application/json"}
         try:
             response = requests.post(
-                f"{self.connection_uri}/account/logout",
-                json=json_body,
-                headers=headers
+                f"{self.connection_uri}/account/logout", json=json_body, headers=headers
             )
 
             response.raise_for_status()
             return OperationResponse.from_string(response.text)
         except requests.ConnectionError as ce:
             return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
         except Exception as e:
-            return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
\ No newline at end of file
+            return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
would reformat src/ru/hse/client/ApiClient.py
--- src/ru/hse/client/Client.py	2026-12-13 14:37:46.409528+00:00
+++ src/ru/hse/client/Client.py	2026-12-13 14:40:50.970439+00:00
@@ -24,11 +24,11 @@
             for oe in exs:
                 if oe.response.code in [
                     OperationResponse.NULL_ARGUMENT,
                     OperationResponse.ALREADY_INITIATED,
                     OperationResponse.UNDEFINED_ERROR,
-                    OperationResponse.CONNECTION_ERROR
+                    OperationResponse.CONNECTION_ERROR,
                 ]:
                     raise oe
                 else:
                     print(oe)
         return account
@@ -42,11 +42,11 @@
                 if oe.response.code in [
                     OperationResponse.NULL_ARGUMENT,
                     OperationResponse.UNDEFINED_ERROR,
                     OperationResponse.CONNECTION_ERROR,
                     OperationResponse.ALREADY_LOGGED,
-                    OperationResponse.NO_USER_INCORRECT_PASSWORD
+                    OperationResponse.NO_USER_INCORRECT_PASSWORD,
                 ]:
                     raise oe
                 else:
                     print(oe)
         return account
@@ -60,11 +60,11 @@
                 if oe.response.code in [
                     OperationResponse.UNDEFINED_ERROR,
                     OperationResponse.NULL_ARGUMENT,
                     OperationResponse.NOT_LOGGED,
                     OperationResponse.INCORRECT_SESSION,
-                    OperationResponse.CONNECTION_ERROR
+                    OperationResponse.CONNECTION_ERROR,
                 ]:
                     raise oe
                 else:
                     print(oe)
         return result
@@ -76,28 +76,28 @@
             return response.body
         if response.code == OperationResponse.INCORRECT_RESPONSE:
             print(response)
         else:
             raise OperationException(response)
-        return float('nan')
+        return float("nan")
 
     @staticmethod
     def withdraw(account, amount):
         response = account.withdraw(amount)
         if response.code == OperationResponse.SUCCEED:
             return response.body
         if response.code == OperationResponse.INCORRECT_RESPONSE:
             print(response)
         else:
             raise OperationException(response)
-        return float('nan')
+        return float("nan")
 
     @staticmethod
     def deposit(account, amount):
         response = account.deposit(amount)
         if response.code == OperationResponse.SUCCEED:
             return response.body
         if response.code == OperationResponse.INCORRECT_RESPONSE:
             print(response)
         else:
             raise OperationException(response)
-        return float('nan')
\ No newline at end of file
+        return float("nan")
would reformat src/ru/hse/client/Client.py
--- tests/ru/hse/client/TestServerClientSystem.py	2026-12-13 14:37:46.363068+00:00
+++ tests/ru/hse/client/TestServerClientSystem.py	2026-12-13 14:40:50.982695+00:00
@@ -39,11 +39,10 @@
             stdout=PIPE,
             stderr=PIPE,
             text=True,
         )
 
-
         _wait_port("127.0.0.1", 7000, timeout_s=12)
 
         yield "local-server"
 
         try:
@@ -67,33 +66,33 @@
 
     def setup_method(self):
         self.client = Client(os.getenv("SERVER_URL", "http://localhost:7000"), None)
 
     def test_client_register_success(self):
-        #arrange
+        # arrange
         rand_value = randint(0, 2000)
         login = f"loginRegisterCorrect_{rand_value}"
 
-        #act
+        # act
         account = self.client.register(login, "somePassword")
 
-        #assert
+        # assert
         assert account is not None
         assert account.active_session
 
         self.client.logout(account)
 
     def test_client_login_success(self):
-        #arrange
+        # arrange
         rand_value = randint(0, 2000)
         login = f"loginCorrectForRelogin_{rand_value}"
         account = self.client.register(login, "somePassword")
         self.client.logout(account)
 
-        #act
+        # act
         account = self.client.login(login, "somePassword")
 
-        #assert
+        # assert
         assert account is not None
         assert account.active_session
 
-        self.client.logout(account)
\ No newline at end of file
+        self.client.logout(account)
would reformat tests/ru/hse/client/TestServerClientSystem.py
--- tests/ru/hse/client/TestServerlessAccountManagerAuth.py	2026-12-13 14:37:46.363491+00:00
+++ tests/ru/hse/client/TestServerlessAccountManagerAuth.py	2026-12-13 14:40:51.045957+00:00
@@ -13,183 +13,245 @@
     def setup_method(self):
         self.data_source = mock.create_autospec(IAccountDataSource)
         self.auth_source = mock.create_autospec(IAuthorizationSource)
 
     def test_login_success(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(
-            correct_password)  # Предположим, что метод существует в классе или импортирован
-        correct_session = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
-
-        #arrange_2
-        account_manager = AccountManager(self.auth_source, self.data_source)
-
-        #act
+            correct_password
+        )  # Предположим, что метод существует в классе или импортирован
+        correct_session = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, correct_session
+        )
+
+        # arrange_2
+        account_manager = AccountManager(self.auth_source, self.data_source)
+
+        # act
         account = account_manager.login(correct_login, correct_password)
 
-        #assert
+        # assert
         assert account is not None, "Account is null after succeed login"
         assert account.active_session == correct_session, "Account session is incorrect"
-        assert len(account_manager.get_exceptions()) == 0, "Exceptions should be empty after successful login"
+        assert (
+            len(account_manager.get_exceptions()) == 0
+        ), "Exceptions should be empty after successful login"
 
     def test_call_login_invalid_credentials(self):
-        #arrange
+        # arrange
         correct_login = "user"
         incorrect_password = "wrongPassword"  # Исправлено: должно отличаться от корректного пароля в коде Java (в оригинале оба были somePassword)
-        encodedIncorrect = AccountManager.get_encoded_password(incorrect_password) if hasattr(AccountManager,
-                                                                                              'get_encoded_password') else ""
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.NO_USER_INCORRECT_PASSWORD, None)
-
-        #arrange_2
-        account_manager = AccountManager(self.auth_source, self.data_source)
-
-        #act
+        encodedIncorrect = (
+            AccountManager.get_encoded_password(incorrect_password)
+            if hasattr(AccountManager, "get_encoded_password")
+            else ""
+        )
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.NO_USER_INCORRECT_PASSWORD, None
+        )
+
+        # arrange_2
+        account_manager = AccountManager(self.auth_source, self.data_source)
+
+        # act
         account = account_manager.login(correct_login, incorrect_password)
         exceptions = account_manager.get_exceptions()
 
         if exceptions:
             exc = exceptions[0]
         else:
             exc = None
 
-        #assert
-        assert account is None, "Account is not null after login with invalid credentials"
-        assert len(exceptions) == 1, "AccountManager contains 0 or >1 exceptions after incorrect credentials login"
+        # assert
+        assert (
+            account is None
+        ), "Account is not null after login with invalid credentials"
+        assert (
+            len(exceptions) == 1
+        ), "AccountManager contains 0 or >1 exceptions after incorrect credentials login"
 
         if exc and isinstance(exc, OperationException):
             response = exc.response
-            assert response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD, "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
-            assert response.body is None, "Response body is not null after incorrect credentials call of login"
+            assert (
+                response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD
+            ), "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
+            assert (
+                response.body is None
+            ), "Response body is not null after incorrect credentials call of login"
         else:
-            raise AssertionError("Response is null after incorrect credentials call of login")
+            raise AssertionError(
+                "Response is null after incorrect credentials call of login"
+            )
 
     def test_call_login_already_logged_remote(self):
-        #arrange
+        # arrange
         correct_login = "user"
         incorrect_password = "somePassword"
         encodedIncorrect = "mocked_encoded"
         correct_session = 1
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.ALREADY_LOGGED, correct_session)
-
-        #arrange_2
-        account_manager = AccountManager(self.auth_source, self.data_source)
-
-        #act
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.ALREADY_LOGGED, correct_session
+        )
+
+        # arrange_2
+        account_manager = AccountManager(self.auth_source, self.data_source)
+
+        # act
         account = account_manager.login(correct_login, incorrect_password)
         exceptions = account_manager.get_exceptions()
         exc = exceptions[0] if exceptions else None
 
         # Asserts
-        assert account is None, "Account не должен быть создан при уже существующей авторизации"
+        assert (
+            account is None
+        ), "Account не должен быть создан при уже существующей авторизации"
         assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
-        assert isinstance(exc, OperationException), "Исключение должно быть типа OperationException"
-        assert exc.response.body == correct_session, f"Session_id в ответе отличается от {correct_session}"
-        assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Неверный код ошибки ALREADY_LOGGED"
+        assert isinstance(
+            exc, OperationException
+        ), "Исключение должно быть типа OperationException"
+        assert (
+            exc.response.body == correct_session
+        ), f"Session_id в ответе отличается от {correct_session}"
+        assert (
+            exc.response.code == OperationResponse.ALREADY_LOGGED
+        ), "Неверный код ошибки ALREADY_LOGGED"
 
     def test_call_login_already_logged_local(self):
-        #arrange
+        # arrange
         correct_login = "user"
         incorrect_password = "somePassword"
         encodedIncorrect = "mocked_encoded"
         correct_session = 1
 
-        #record
+        # record
         self.auth_source.login.side_effect = [
             OperationResponse(OperationResponse.SUCCEED, correct_session),
-            OperationResponse(OperationResponse.ALREADY_LOGGED, correct_session)]
-
-        #arrange_2
+            OperationResponse(OperationResponse.ALREADY_LOGGED, correct_session),
+        ]
+
+        # arrange_2
         account_manager = AccountManager(self.auth_source, self.data_source)
         account_manager.login(correct_login, incorrect_password)
 
-        #act
+        # act
         account = account_manager.login(correct_login, incorrect_password)
         exceptions = account_manager.get_exceptions()
-        exc = exceptions[-1] if exceptions else None  # Последний exception после повторного вызова login
+        exc = (
+            exceptions[-1] if exceptions else None
+        )  # Последний exception после повторного вызова login
 
         # Asserts аналогичны предыдущему тесту с поправкой на локальный кеш:
-        assert account is None, "Account is not null after already logged state from local cache for login"
-        assert len(
-            exceptions) == 1, "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
-        assert isinstance(exc,
-                          OperationException), "Response is null after already logged state from local cache for login"
-        assert exc.response.body == correct_session, "Response body is equal to already logged session after already logged state from local cache for login"
-        assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Response code is not ALREADY LOGGED after already logged state from local cache for login"
-
-
-    #here
+        assert (
+            account is None
+        ), "Account is not null after already logged state from local cache for login"
+        assert (
+            len(exceptions) == 1
+        ), "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
+        assert isinstance(
+            exc, OperationException
+        ), "Response is null after already logged state from local cache for login"
+        assert (
+            exc.response.body == correct_session
+        ), "Response body is equal to already logged session after already logged state from local cache for login"
+        assert (
+            exc.response.code == OperationResponse.ALREADY_LOGGED
+        ), "Response code is not ALREADY LOGGED after already logged state from local cache for login"
+
+    # here
     def test_logout_success(self):
         # arrange
         correct_login = "user"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         correct_session = 1
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, correct_session
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
 
         # arrange_2
         account_manager = AccountManager(self.auth_source, self.data_source)
         account = account_manager.login(correct_login, correct_password)
 
         # act
         logout_result = account_manager.logout(account)
 
         # assert
-        assert logout_result is True, "False returned after succeed call of logout on correct state and credentials"
-        assert len(
-            account_manager.get_exceptions()) == 0, "Exceptions happens during succeed call of logout on correct state and credentials"
-
+        assert (
+            logout_result is True
+        ), "False returned after succeed call of logout on correct state and credentials"
+        assert (
+            len(account_manager.get_exceptions()) == 0
+        ), "Exceptions happens during succeed call of logout on correct state and credentials"
 
     def test_logout_not_logged_remote(self):
         # arrange
         correct_login = "user"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         correct_session = 1
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, correct_session
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
 
         # arrange_2
         account_manager = AccountManager(self.auth_source, self.data_source)
         account = account_manager.login(correct_login, correct_password)
 
         # act
         logout_result = account_manager.logout(account)
         exc = account_manager.get_exceptions()[0]
 
         # assert
-        assert logout_result is False, "Logout result is true for not_logged code from remote server during logout"
-        assert len(
-            account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for not_logged code from remote server during logout"
-        assert exc.response is not None, "Response is null for not_logged code from remote server during logout"
-        assert exc.response.body is None, "Response body is null for NOT LOGGED not_logged code from remote server during logout"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED not_logged code from remote server during logout"
-
+        assert (
+            logout_result is False
+        ), "Logout result is true for not_logged code from remote server during logout"
+        assert (
+            len(account_manager.get_exceptions()) == 1
+        ), "There are 0 or >1 exceptions for not_logged code from remote server during logout"
+        assert (
+            exc.response is not None
+        ), "Response is null for not_logged code from remote server during logout"
+        assert (
+            exc.response.body is None
+        ), "Response body is null for NOT LOGGED not_logged code from remote server during logout"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "Response code is not NOT LOGGED not_logged code from remote server during logout"
 
     def test_logout_not_logged_local(self):
         # arrange
         correct_login = "user"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         correct_session = 1
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, correct_session
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
 
         # arrange_2
         account_manager = AccountManager(self.auth_source, self.data_source)
         account = account_manager.login(correct_login, correct_password)
         account_manager.logout(account)  # First logout call
@@ -197,17 +259,25 @@
         # act
         logout_result = account_manager.logout(account)  # Second logout attempt
         exc = account_manager.get_exceptions()[0]
 
         # assert
-        assert logout_result is False, "Logout result is true for logout call with no account in cache"
-        assert len(
-            account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for logout call with no account in cache"
-        assert exc.response is not None, "Response is null for logout call with no account in cache"
-        assert exc.response.body is None, "Response body is not null for logout call with no account in cache"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED for logout call with no account in cache"
-
+        assert (
+            logout_result is False
+        ), "Logout result is true for logout call with no account in cache"
+        assert (
+            len(account_manager.get_exceptions()) == 1
+        ), "There are 0 or >1 exceptions for logout call with no account in cache"
+        assert (
+            exc.response is not None
+        ), "Response is null for logout call with no account in cache"
+        assert (
+            exc.response.body is None
+        ), "Response body is not null for logout call with no account in cache"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "Response code is not NOT LOGGED for logout call with no account in cache"
 
     def test_account_manager_init_null_argument_first(self):
         # arrange
         manager = None
         data_source = "some_data_source"  # Предполагаем, что dataSource передается как параметр в Java-версии
@@ -215,69 +285,91 @@
         # act
         with pytest.raises(OperationException) as excinfo:
             AccountManager(None, self.data_source)
 
         exc = excinfo.value
-        assert exc is not None, "Exception is null after account manager init with first null argument"
-        assert exc.response is not None, "Exception response is null after account manager init with first null argument"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
-            "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
-        assert exc.response.body is None, \
-            "Exception response body is not null after account manager init with first null argument"
-
+        assert (
+            exc is not None
+        ), "Exception is null after account manager init with first null argument"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after account manager init with first null argument"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after account manager init with first null argument"
 
     def test_account_manager_init_null_argument_second(self):
         # arrange
         # act
         with pytest.raises(OperationException) as excinfo:
             AccountManager(self.auth_source, None)
 
         exc = excinfo.value
-        assert exc is not None, "Exception is null after account manager init with second null argument"
-        assert exc.response is not None, "Exception response is null after account manager init with second null argument"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
-            "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
-        assert exc.response.body is None, \
-            "Exception response body is not null after account manager init with second null argument"
-
+        assert (
+            exc is not None
+        ), "Exception is null after account manager init with second null argument"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after account manager init with second null argument"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after account manager init with second null argument"
 
     def test_account_manager_init_null_argument_both(self):
         # arrange
         # act
         with pytest.raises(OperationException) as excinfo:
             AccountManager(None, None)
 
         exc = excinfo.value
-        assert exc is not None, "Exception is null after account manager init with both null arguments"
-        assert exc.response is not None, "Exception response is null after account manager init with both null arguments"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
-            "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
-        assert exc.response.body is None, \
-            "Exception response body is not null after account manager init with both null arguments"
-
+        assert (
+            exc is not None
+        ), "Exception is null after account manager init with both null arguments"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after account manager init with both null arguments"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after account manager init with both null arguments"
 
     # Тесты для login с null аргументами
     def test_login_null_argument_first(self):
         # arrange
         account_manager = AccountManager(self.auth_source, self.data_source)
 
         # act
         account = account_manager.login(None, "password")
-        exceptions = account_manager.get_exceptions()  # Предполагаем метод get_exceptions() вместо Java-коллекции
+        exceptions = (
+            account_manager.get_exceptions()
+        )  # Предполагаем метод get_exceptions() вместо Java-коллекции
         exc = exceptions[0] if exceptions else None
 
         # Assert
-        assert account is None, "Account is not null after login call with first null argument"
-        assert len(exceptions) == 1, \
-            "There are 0 or >1 exceptions after login call with first null argument"
-        assert exc.response is not None, \
-            "Exception response is null after login call with first null argument"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
-            "Exception response code is not NULL ARGUMENT after login call with first null argument"
-        assert exc.response.body is None, \
-            "Exception response body is not null after login call with first null argument"
-
+        assert (
+            account is None
+        ), "Account is not null after login call with first null argument"
+        assert (
+            len(exceptions) == 1
+        ), "There are 0 or >1 exceptions after login call with first null argument"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after login call with first null argument"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after login call with first null argument"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after login call with first null argument"
 
     def test_login_null_argument_second(self):
         # arrange
         account_manager = AccountManager(self.auth_source, self.data_source)
 
@@ -285,16 +377,25 @@
         account = account_manager.login("user1", None)
         exceptions = account_manager.get_exceptions()
         exc = exceptions[0] if exceptions else None
 
         # assert
-        assert account is None, "Account is not null after login call with second null argument"
-        assert len(exceptions) == 1, "There are 0 or >1 exceptions after login call with second null argument"
-        assert exc.response is not None, "Exception response is null after login call with second null argument"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after login call with second null argument"
-        assert exc.response.body is None, "Exception response body is not null after login call with second null argument"
-
+        assert (
+            account is None
+        ), "Account is not null after login call with second null argument"
+        assert (
+            len(exceptions) == 1
+        ), "There are 0 or >1 exceptions after login call with second null argument"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after login call with second null argument"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after login call with second null argument"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after login call with second null argument"
 
     def test_logout_null_account(self):
         # arrange
         account_manager = AccountManager(self.auth_source, self.data_source)
 
@@ -302,16 +403,25 @@
         logout_result = account_manager.logout(None)
         exceptions = account_manager.get_exceptions()
         exc = exceptions[0] if exceptions else None
 
         # assert
-        assert not logout_result, "Logout result is true after logout call with null argument"
-        assert len(exceptions) == 1, "There are 0 or >1 exceptions after logout call with null argument"
-        assert exc.response is not None, "Exception response is null after logout call with null argument"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after logout call with null argument"
-        assert exc.response.body is None, "Exception response body is not null after logout call with null argument"
-
+        assert (
+            not logout_result
+        ), "Logout result is true after logout call with null argument"
+        assert (
+            len(exceptions) == 1
+        ), "There are 0 or >1 exceptions after logout call with null argument"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after logout call with null argument"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after logout call with null argument"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after logout call with null argument"
 
     def test_logout_incorrect_session(self):
         # arrange
         correct_login = "user"
         correct_password = "somePassword"
@@ -319,12 +429,16 @@
         correct_session = 1
         incorrect_session = 9
         delta_correct_deposit = 100.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.INCORRECT_SESSION, None)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, correct_session
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.INCORRECT_SESSION, None
+        )
 
         # arrange_2
         account_manager = AccountManager(self.auth_source, self.data_source)
         account = account_manager.login(correct_login, correct_password)
         account.active_session = incorrect_session  # assuming activeSession is named as active_session in Python
@@ -333,10 +447,20 @@
         logout_result = account_manager.logout(account)
         exceptions = account_manager.get_exceptions()
         exc = exceptions[0] if exceptions else None
 
         # assert
-        assert not logout_result, "logout result is true for logout call with server answer INCORRECT SESSION"
-        assert len(exceptions) == 1, "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
-        assert exc.response is not None, "Exception response is null for logout call with server answer INCORRECT SESSION"
-        assert exc.response.code == OperationResponse.INCORRECT_SESSION, "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
-        assert exc.response.body is None, "Exception response body is not null for logout call with server answer INCORRECT SESSION"
+        assert (
+            not logout_result
+        ), "logout result is true for logout call with server answer INCORRECT SESSION"
+        assert (
+            len(exceptions) == 1
+        ), "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
+        assert (
+            exc.response is not None
+        ), "Exception response is null for logout call with server answer INCORRECT SESSION"
+        assert (
+            exc.response.code == OperationResponse.INCORRECT_SESSION
+        ), "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null for logout call with server answer INCORRECT SESSION"
would reformat tests/ru/hse/client/TestServerlessAccountManagerAuth.py
--- tests/ru/hse/client/TestServerlessAccountModuleData.py	2026-12-13 14:37:46.363299+00:00
+++ tests/ru/hse/client/TestServerlessAccountModuleData.py	2026-12-13 14:40:51.083861+00:00
@@ -11,262 +11,331 @@
 class TestServerlessAccountModuleData:
     def setup_method(self):
         self.data_source = mock.create_autospec(IAccountDataSource)
 
     def test_deposit_no_source(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         delta_correct = 100.0
         account = Account(correct_login)
         account.active_session = correct_session
 
-        #act
+        # act
         response = account.deposit(delta_correct)
 
-        #assert
-        assert response is not None, "Deposit function return is null for connection error"
-        assert response.code == OperationResponse.CONNECTION_ERROR, "Error code incorrect during deposit"
+        # assert
+        assert (
+            response is not None
+        ), "Deposit function return is null for connection error"
+        assert (
+            response.code == OperationResponse.CONNECTION_ERROR
+        ), "Error code incorrect during deposit"
         assert response.body is None, "Body should be null for connection error"
 
     def test_deposit_success(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         delta_correct = 100.0
 
-        #record
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct)
-
-        #arrange_2
-        account = Account(correct_login)
-        account.init_data_storage(self.data_source)  # Метод инициализации dataSource, возможно другой название
-        account.active_session = correct_session
-
-        #act
+        # record
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct
+        )
+
+        # arrange_2
+        account = Account(correct_login)
+        account.init_data_storage(
+            self.data_source
+        )  # Метод инициализации dataSource, возможно другой название
+        account.active_session = correct_session
+
+        # act
         response = account.deposit(delta_correct)
 
-        #assert
+        # assert
         assert response is not None, "Response is null for correct deposit"
-        assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct deposit"
-        assert response.body is not None, "Response data field is null for correct deposit"
-        assert isinstance(response.body, float), "Response data field value has incorrect type for correct deposit"
-        assert math.isclose(response.body, delta_correct,
-                            rel_tol=1e-3), "Returned balance after correct deposit is not equal to value added by deposit"
+        assert (
+            response.code == OperationResponse.SUCCEED
+        ), "Response code is not succeed for correct deposit"
+        assert (
+            response.body is not None
+        ), "Response data field is null for correct deposit"
+        assert isinstance(
+            response.body, float
+        ), "Response data field value has incorrect type for correct deposit"
+        assert math.isclose(
+            response.body, delta_correct, rel_tol=1e-3
+        ), "Returned balance after correct deposit is not equal to value added by deposit"
 
     # Для параметраризованных тестов:
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR,
-    ])
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_deposit_exceptions(self, exception_code):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         delta_correct = 100.0
 
-        #record
+        # record
         self.data_source.deposit.return_value = OperationResponse(exception_code, None)
 
-        #arrange_2
-        account = Account(correct_login)
-        account.init_data_storage(self.data_source)
-        account.active_session = correct_session
-
-        #act
+        # arrange_2
+        account = Account(correct_login)
+        account.init_data_storage(self.data_source)
+        account.active_session = correct_session
+
+        # act
         response = account.deposit(delta_correct)
 
-        #assert
+        # assert
         code_message = OperationResponse.code_to_error_message(exception_code)
-        assert response is not None, f"Response is null on deposit with system code({code_message})"
-        assert response.code == exception_code, f"Response return value is not expected system code for incorrect deposit ({code_message})"
-        assert response.body is None, f"Reponse data field is not null for server code where it needs to be so({code_message})"
+        assert (
+            response is not None
+        ), f"Response is null on deposit with system code({code_message})"
+        assert (
+            response.code == exception_code
+        ), f"Response return value is not expected system code for incorrect deposit ({code_message})"
+        assert (
+            response.body is None
+        ), f"Reponse data field is not null for server code where it needs to be so({code_message})"
 
     def test_withdraw_no_source(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         delta_withdraw = 100.0
         account = Account(correct_login)
         account.active_session = correct_session  # Здесь может быть ошибка, если session не инициализирована корректно
 
-        #act
+        # act
         response = account.withdraw(delta_withdraw)
 
-        #assert
-        assert response is not None, "Response is not null for withdraw on not connected account"
-        assert response.code == OperationResponse.CONNECTION_ERROR, "Response code is not connection error for not connected account and withdraw call"
-        assert response.body is None, "Response code is not null for withdraw on not connected account"
+        # assert
+        assert (
+            response is not None
+        ), "Response is not null for withdraw on not connected account"
+        assert (
+            response.code == OperationResponse.CONNECTION_ERROR
+        ), "Response code is not connection error for not connected account and withdraw call"
+        assert (
+            response.body is None
+        ), "Response code is not null for withdraw on not connected account"
 
     def test_withdraw_no_money(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         init_balance = 50.0
         delta_too_much_withdraw = 100.0
 
-        #record
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NO_MONEY, init_balance)
-
-        #arrange_2
+        # record
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.NO_MONEY, init_balance
+        )
+
+        # arrange_2
         account = Account(correct_login)
         account.init_data_storage(self.data_source)
         account.active_session = correct_session
 
         # Act
         response = account.withdraw(delta_too_much_withdraw)
 
         # Assert
         assert response is not None, "Response is null for too-much call on withdraw"
-        assert response.code == OperationResponse.NO_MONEY, "Response code is not NO_MONEY for too-much withdraw call"
-        assert math.isclose(response.body, init_balance,
-                            rel_tol=1e-3), "Response data is not a start balance for NO_MONEY on too-much withdraw"
+        assert (
+            response.code == OperationResponse.NO_MONEY
+        ), "Response code is not NO_MONEY for too-much withdraw call"
+        assert math.isclose(
+            response.body, init_balance, rel_tol=1e-3
+        ), "Response data is not a start balance for NO_MONEY on too-much withdraw"
 
     def test_withdraw_success(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         init_balance = 100.0
         delta_correct_deposit = 100.0
         delta_correct_withdraw = 100.0
 
-        #record
-        deposit_response = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
-        withdraw_response = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit - delta_correct_withdraw)
+        # record
+        deposit_response = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct_deposit
+        )
+        withdraw_response = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct_deposit - delta_correct_withdraw
+        )
         self.data_source.deposit.return_value = deposit_response
         self.data_source.withdraw.return_value = withdraw_response
 
-        #arrange_2
+        # arrange_2
         account = Account(correct_login)
         account.init_data_storage(self.data_source)
         account.active_session = correct_session
         account.deposit(delta_correct_deposit)
 
-        #act
+        # act
         response = account.withdraw(delta_correct_withdraw)
 
-        #assert
+        # assert
         assert response is not None, "Response is null for correct withdraw"
-        assert response.code == OperationResponse.SUCCEED, "Response code is not Succeed for correct withdraw"
-        assert response.body is not None, "Response data is null when it needs to be not-null for correct withdraw"
-        assert isinstance(response.body, float), "Response data type is not Double as expected for correct withdraw"
-        assert math.isclose(response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3), \
-            "Withdraw result is not equal to deposit-withdraw for correct withdraw"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR
-    ])
+        assert (
+            response.code == OperationResponse.SUCCEED
+        ), "Response code is not Succeed for correct withdraw"
+        assert (
+            response.body is not None
+        ), "Response data is null when it needs to be not-null for correct withdraw"
+        assert isinstance(
+            response.body, float
+        ), "Response data type is not Double as expected for correct withdraw"
+        assert math.isclose(
+            response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3
+        ), "Withdraw result is not equal to deposit-withdraw for correct withdraw"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_withdraw_exceptions(self, exception_code):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         init_balance = 50.0
         delta_correct_withdraw = 100.0
 
-        #record
+        # record
         self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
 
-        #arrange_2
-        account = Account(correct_login)
-        account.init_data_storage(self.data_source)
-        account.active_session = correct_session
-
-        #act
+        # arrange_2
+        account = Account(correct_login)
+        account.init_data_storage(self.data_source)
+        account.active_session = correct_session
+
+        # act
         response = account.withdraw(delta_correct_withdraw)
 
-        #assert
-        assert response is not None, (
-            f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
-        )
-        assert response.code == exception_code, (
-            f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
-        )
-        assert response.body is None, (
-            f"Withdraw result body not null for server code {OperationResponse.code_to_error_message(exception_code)}"
-        )
+        # assert
+        assert (
+            response is not None
+        ), f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
+        assert (
+            response.code == exception_code
+        ), f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
+        assert (
+            response.body is None
+        ), f"Withdraw result body not null for server code {OperationResponse.code_to_error_message(exception_code)}"
 
     def test_get_balance_no_source(self):
-        #arrange
-        correct_login = "user"
-        correct_session = 1
-        account = Account(correct_login)
-        account.active_session = correct_session
-
-        #act
+        # arrange
+        correct_login = "user"
+        correct_session = 1
+        account = Account(correct_login)
+        account.active_session = correct_session
+
+        # act
         response = account.get_balance()
 
-        #assert
-        assert response is not None, (
-            "Response is null for getBalance on not connected account"
-        )
-        assert response.code == OperationResponse.CONNECTION_ERROR, (
-            f"Expected CONNECTION_ERROR but got Connection error in getBalance test"
-        )
-        assert response.body is None, (
-            "Response data body should be None when no dataSource initialized"
-        )
+        # assert
+        assert (
+            response is not None
+        ), "Response is null for getBalance on not connected account"
+        assert (
+            response.code == OperationResponse.CONNECTION_ERROR
+        ), f"Expected CONNECTION_ERROR but got Connection error in getBalance test"
+        assert (
+            response.body is None
+        ), "Response data body should be None when no dataSource initialized"
 
     def test_get_balance_success(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         init_balance = 50.0
 
-        #record
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, init_balance)
-
-        #arrange_2
-        account = Account(correct_login)
-        account.init_data_storage(self.data_source)
-        account.active_session = correct_session
-
-        #act
+        # record
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, init_balance
+        )
+
+        # arrange_2
+        account = Account(correct_login)
+        account.init_data_storage(self.data_source)
+        account.active_session = correct_session
+
+        # act
         response = account.get_balance()
 
         assert response is not None, "Response is null for correct getBalance"
-        assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct getBalance"
-        assert response.body is not None, "Response data is null where it needs to be not null for correct getBalance"
-        assert isinstance(response.body, float), "Response data have incorrect type for correct getBalance"
-        assert math.isclose(response.body, init_balance,
-                            rel_tol=1e-3), "Response data is not equal to balance according to correct getBalance"
+        assert (
+            response.code == OperationResponse.SUCCEED
+        ), "Response code is not succeed for correct getBalance"
+        assert (
+            response.body is not None
+        ), "Response data is null where it needs to be not null for correct getBalance"
+        assert isinstance(
+            response.body, float
+        ), "Response data have incorrect type for correct getBalance"
+        assert math.isclose(
+            response.body, init_balance, rel_tol=1e-3
+        ), "Response data is not equal to balance according to correct getBalance"
 
     # Параметризованный тест для проверки исключений
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR
-    ])
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_get_balance_exceptions(self, exception_code):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         init_balance = 50.0
 
-        #record
+        # record
         error_response = OperationResponse(exception_code, None)
         self.data_source.get_balance.return_value = error_response
 
-        #arrange_2
-        account = Account(correct_login)
-        account.init_data_storage(self.data_source)
-        account.active_session = correct_session
-
-        #act
+        # arrange_2
+        account = Account(correct_login)
+        account.init_data_storage(self.data_source)
+        account.active_session = correct_session
+
+        # act
         response = account.get_balance()
 
-        #assert
-        assert response is not None, f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
-        assert response.code == exception_code, f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
-        assert response.body is None, f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
+        # assert
+        assert (
+            response is not None
+        ), f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
+        assert (
+            response.code == exception_code
+        ), f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
+        assert (
+            response.body is None
+        ), f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
 
     def test_account_get_login(self):
-        #arrange
-        correct_login = "user"
-
-        #act
-        account = Account(correct_login)
-
-        #assert
-        assert correct_login == account.get_login(), "account login is not equal to passed throw constructor"
+        # arrange
+        correct_login = "user"
+
+        # act
+        account = Account(correct_login)
+
+        # assert
+        assert (
+            correct_login == account.get_login()
+        ), "account login is not equal to passed throw constructor"
would reformat tests/ru/hse/client/TestServerlessAccountModuleData.py
--- tests/ru/hse/client/TestServerlessClientIntegrationAuth.py	2026-12-13 14:37:46.362872+00:00
+++ tests/ru/hse/client/TestServerlessClientIntegrationAuth.py	2026-12-13 14:40:51.132476+00:00
@@ -1,6 +1,5 @@
-
 import pytest
 from unittest import mock
 
 from ru.hse.OperationException import OperationException
 from ru.hse.Account import Account
@@ -8,136 +7,172 @@
 from ru.hse.client.AccountManager import AccountManager
 from ru.hse.client.Client import Client
 from ru.hse.IAuthorizationSource import IAuthorizationSource
 from ru.hse.IAccountDataSource import IAccountDataSource
 
+
 class TestServerlessClientIntegrationAuth:
     def setup_method(self):
         self.data_source = mock.create_autospec(IAccountDataSource)
         self.auth_source = mock.create_autospec(IAuthorizationSource)
 
-
     def test_client_login_correct_success(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-
-        #act
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+
+        # act
         account = client.login(correct_login, correct_password)
 
-        #assert
+        # assert
         assert account is not None, "Account is null after succeed login"
-        assert account.active_session == session_id, "Active session incorrect after correct login"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.NO_USER_INCORRECT_PASSWORD,
-        OperationResponse.ALREADY_LOGGED
-    ])
+        assert (
+            account.active_session == session_id
+        ), "Active session incorrect after correct login"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.NO_USER_INCORRECT_PASSWORD,
+            OperationResponse.ALREADY_LOGGED,
+        ],
+    )
     def test_client_login_exceptions(self, exception_code):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(exception_code, session_id)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-
-        #act
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            exception_code, session_id
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+
+        # act
         with pytest.raises(OperationException) as excinfo:
-            client.login(correct_login, correct_password)#, f"Exception not thrown after some server code({OperationResponse.code_to_error_message(exception_code)})"
-
-        #assert
-        assert excinfo.value.response.code == exception_code, "Exception code is not relevant to server answer"
+            client.login(
+                correct_login, correct_password
+            )  # , f"Exception not thrown after some server code({OperationResponse.code_to_error_message(exception_code)})"
+
+        # assert
+        assert (
+            excinfo.value.response.code == exception_code
+        ), "Exception code is not relevant to server answer"
 
     def test_client_logout_login_correct_success(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-
-
-        #arrange_2
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)
 
-        #act
-        a = client.login(correct_login, correct_password)
-
-        #assert
-        assert a is not None, "Login - logout - login sequence needs to be succeed but it is not"
+        # act
+        a = client.login(correct_login, correct_password)
+
+        # assert
+        assert (
+            a is not None
+        ), "Login - logout - login sequence needs to be succeed but it is not"
 
     def test_client_login_login_already_logged(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-
-        #record
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+
+        # record
         self.auth_source.login.side_effect = [
             OperationResponse(OperationResponse.SUCCEED, session_id),
-            OperationResponse(OperationResponse.ALREADY_LOGGED, None)
+            OperationResponse(OperationResponse.ALREADY_LOGGED, None),
         ]
 
-        #arrange_2
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         client.login(correct_login, correct_password)
 
-        #act
+        # act
         with pytest.raises(OperationException) as excinfo:
-            client.login(correct_login, correct_password), "Exception not thrown for login after some server code(" + OperationResponse.code_to_error_message(OperationResponse.ALREADY_LOGGED) + ")"
-
-        #assert
+            client.login(
+                correct_login, correct_password
+            ), "Exception not thrown for login after some server code(" + OperationResponse.code_to_error_message(
+                OperationResponse.ALREADY_LOGGED
+            ) + ")"
+
+        # assert
         exc = excinfo.value
-        assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Logout failed after succeed local login"
+        assert (
+            exc.response.code == OperationResponse.ALREADY_LOGGED
+        ), "Logout failed after succeed local login"
 
     # clientLogoutNotLoggedRemote
     def test_client_logout_not_logged_remote(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-        a = client.login(correct_login, correct_password)
-
-        #act
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+        a = client.login(correct_login, correct_password)
+
+        # act
         with pytest.raises(OperationException) as excinfo:
             client.logout(a)
 
         exc = excinfo.value
 
-        #assert
-        assert exc is not None, "server returned not logged logout is not resulted by non-empty exeption"
-        assert exc.response is not None, "server returned not logged logout causes null response"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "server returned not logged logout causes non NOT LOGGER return code"
+        # assert
+        assert (
+            exc is not None
+        ), "server returned not logged logout is not resulted by non-empty exeption"
+        assert (
+            exc.response is not None
+        ), "server returned not logged logout causes null response"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "server returned not logged logout causes non NOT LOGGER return code"
 
     def test_client_logout_not_logged_local(self):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
@@ -152,87 +187,114 @@
         with pytest.raises(OperationException) as exc_info:
             client.logout(a)
 
         # assert
         exc = exc_info.value
-        assert exc is not None, "not logged logout is not resulted by non-empty exeption"
+        assert (
+            exc is not None
+        ), "not logged logout is not resulted by non-empty exeption"
         assert exc.response is not None, "not logged logout causes null response"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "not logged logout causes non NOT LOGGER return code"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "not logged logout causes non NOT LOGGER return code"
 
     def test_client_logout_logged_success(self):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-
-        #arrange_2
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
 
         # act
         result = client.logout(a)
 
         # assert
         assert result is True, "Logout not succeed but it tends to be so"
 
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR,
-    ])
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_logout_exceptions(self, exception_code):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
         self.auth_source.logout.return_value = OperationResponse(exception_code, None)
 
-        #arrange_2
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
 
         # act
         with pytest.raises(OperationException) as exc_info:
-            client.logout(a), f"Exception not thrown for logout after some server code({OperationResponse.code_to_error_message(exception_code)})"
+            client.logout(
+                a
+            ), f"Exception not thrown for logout after some server code({OperationResponse.code_to_error_message(exception_code)})"
 
         # assert
         exc = exc_info.value
-        assert exc.response is not None, "Exception responce object is null after incorrect login"
-        assert exc.response.code == exception_code, "Exception code is not relevant to server answer"
+        assert (
+            exc.response is not None
+        ), "Exception responce object is null after incorrect login"
+        assert (
+            exc.response.code == exception_code
+        ), "Exception code is not relevant to server answer"
 
     def test_client_double_logout_logged_success(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)  # Предположим, что метод get_encoded_password имитирован или существует в классе (используется как есть)
-        session_id = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(
+            correct_password
+        )  # Предположим, что метод get_encoded_password имитирован или существует в классе (используется как есть)
+        session_id = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
         self.auth_source.logout.side_effect = [
             OperationResponse(OperationResponse.SUCCEED, None),
-            OperationResponse(OperationResponse.NOT_LOGGED, None)
+            OperationResponse(OperationResponse.NOT_LOGGED, None),
         ]
 
-        #arrange_2
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
         client.logout(account)
 
-        #act
+        # act
         with pytest.raises(OperationException) as exc_info:
             client.logout(account)
 
         exc = exc_info.value
 
-        #assert
-        assert exc is not None, "second attempt logout is not resulted by non-empty exeption"
+        # assert
+        assert (
+            exc is not None
+        ), "second attempt logout is not resulted by non-empty exeption"
         assert exc.response is not None, "second attempt logout causes null response"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "second attempt logout causes non NOT LOGGER return code"
\ No newline at end of file
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "second attempt logout causes non NOT LOGGER return code"
would reformat tests/ru/hse/client/TestServerlessClientIntegrationAuth.py
--- tests/ru/hse/client/TestServerlessClientIntegrationData.py	2026-12-13 14:37:46.363668+00:00
+++ tests/ru/hse/client/TestServerlessClientIntegrationData.py	2026-12-13 14:40:51.226827+00:00
@@ -1,6 +1,5 @@
-
 import pytest
 from unittest import mock
 
 from ru.hse.OperationException import OperationException
 from ru.hse.client.Client import Client
@@ -14,170 +13,227 @@
     def setup_method(self):
         self.data_source = mock.create_autospec(IAccountDataSource)
         self.auth_source = mock.create_autospec(IAuthorizationSource)
 
     def test_client_get_balance_correct_success(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-        start_balance = 0.0
-
-        #record (имитируем поведение)
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-        a = client.login(correct_login, correct_password)
-
-        #act
-        ret_balance = Client.get_balance(a)  # сохраняем оригинальное имя метода getBalance в camelCase как есть
-
-        #assert (сохраняем оригинальный текст)
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+        start_balance = 0.0
+
+        # record (имитируем поведение)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, start_balance
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+        a = client.login(correct_login, correct_password)
+
+        # act
+        ret_balance = Client.get_balance(
+            a
+        )  # сохраняем оригинальное имя метода getBalance в camelCase как есть
+
+        # assert (сохраняем оригинальный текст)
         assert start_balance == ret_balance, "Start balance not equal to expected one"
 
     def test_client_get_balance_local_not_logged_exceptions(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-        start_balance = 0.0
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.NOT_LOGGED, start_balance)
-
-        #arrange_2
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+        start_balance = 0.0
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, start_balance
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)
 
-        #act & assert (сохраняем оригинальный текст с Java-шаблонами)
+        # act & assert (сохраняем оригинальный текст с Java-шаблонами)
         with pytest.raises(OperationException) as excinfo:
             Client.get_balance(
-                a), "Exception not thrown for getBalance after some server code(" + OperationResponse.code_to_error_message(
-                OperationResponse.NOT_LOGGED) + ")"
+                a
+            ), "Exception not thrown for getBalance after some server code(" + OperationResponse.code_to_error_message(
+                OperationResponse.NOT_LOGGED
+            ) + ")"
         exc = excinfo.value
 
-        #assert (сохраняем оригинальный текст)
-        assert exc.response is not None, "Exception responce is null during incorrect getBalance"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "Exception code is not relevant to server answer during incorrect getBalance"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR
-    ])
+        # assert (сохраняем оригинальный текст)
+        assert (
+            exc.response is not None
+        ), "Exception responce is null during incorrect getBalance"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "Exception code is not relevant to server answer during incorrect getBalance"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_get_balance_exceptions(self, exception_code):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-        start_balance = 0.0
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.get_balance.return_value = OperationResponse(exception_code, start_balance)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-        a = client.login(correct_login, correct_password)
-
-        #act & assert (сохраняем оригинальный текст с Java-шаблонами и параметризацию)
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+        start_balance = 0.0
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            exception_code, start_balance
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+        a = client.login(correct_login, correct_password)
+
+        # act & assert (сохраняем оригинальный текст с Java-шаблонами и параметризацию)
         with pytest.raises(OperationException) as excinfo:
             Client.get_balance(
-                a), "Exception not thrown for getBalance after some server code(" + OperationResponse.code_to_error_message(
-                exception_code) + ")"
+                a
+            ), "Exception not thrown for getBalance after some server code(" + OperationResponse.code_to_error_message(
+                exception_code
+            ) + ")"
         exc = excinfo.value
 
-        #assert (сохраняем оригинальный текст)
+        # assert (сохраняем оригинальный текст)
         error_message = OperationResponse.code_to_error_message(
-            exception_code)  # сохраняем оригинальное имя метода codeToErrorMessage как есть
-        assert exc.response is not None, f"Exception responce is null during exceptio({error_message}) on getBalance"
-        assert exc.response.code == exception_code, f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"
+            exception_code
+        )  # сохраняем оригинальное имя метода codeToErrorMessage как есть
+        assert (
+            exc.response is not None
+        ), f"Exception responce is null during exceptio({error_message}) on getBalance"
+        assert (
+            exc.response.code == exception_code
+        ), f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"
 
     def test_client_deposit_correct_success(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         delta_correct_deposit = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-        a = client.login(correct_login, correct_password)
-
-        #act
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct_deposit
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+        a = client.login(correct_login, correct_password)
+
+        # act
         ret_balance = client.deposit(a, delta_correct_deposit)
 
-        #assert
-        assert ret_balance == delta_correct_deposit, "returned balance after correct deposit not equal to expected one"
+        # assert
+        assert (
+            ret_balance == delta_correct_deposit
+        ), "returned balance after correct deposit not equal to expected one"
 
     def test_client_deposit_correct_get_balance_test_success(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         delta_correct_deposit = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
-
-        #arrange_2
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct_deposit
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct_deposit
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.deposit(a, delta_correct_deposit)  # act part of deposit
 
-        #act for get balance
+        # act for get balance
         ret_balance = client.get_balance(a)
 
-        #assert
-        assert ret_balance == delta_correct_deposit, "getBalance after correct deposit not equal to expected one"
+        # assert
+        assert (
+            ret_balance == delta_correct_deposit
+        ), "getBalance after correct deposit not equal to expected one"
 
     def test_client_deposit_local_not_logged_exception(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         start_balance = 0.0
         delta_correct_deposit = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
-
-        #arrange_2
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)  # perform logout
 
-        #act
+        # act
         with pytest.raises(OperationException) as excinfo:
-            client.deposit(a,
-                           delta_correct_deposit), "Exception not thrown for deposit after some server code(" + OperationResponse.code_to_error_message(
-                OperationResponse.NOT_LOGGED) + ")"
+            client.deposit(
+                a, delta_correct_deposit
+            ), "Exception not thrown for deposit after some server code(" + OperationResponse.code_to_error_message(
+                OperationResponse.NOT_LOGGED
+            ) + ")"
         exc = excinfo.value
 
-        #assert
-        assert exc.response is not None, "Exception responce is null for exception on incorrect deposit"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, (
-            "Exception code is not relevant to server answer for exception on incorrect deposit")
+        # assert
+        assert (
+            exc.response is not None
+        ), "Exception responce is null for exception on incorrect deposit"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "Exception code is not relevant to server answer for exception on incorrect deposit"
 
     def test_client_deposit_not_logged_exception_get_balance(self):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
@@ -185,15 +241,25 @@
         session_id = 1
         start_balance = 0.0
         delta_correct_deposit = 100.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, start_balance
+        )
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)
@@ -207,47 +273,60 @@
 
         # act
         balance_after = Client.get_balance(a)
 
         # assert
-        assert start_balance == balance_after, "After not logged deposit balance was changed"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR,
-    ])
+        assert (
+            start_balance == balance_after
+        ), "After not logged deposit balance was changed"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_deposit_exceptions(self, exception_code):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         delta_correct_deposit = 100.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
         self.data_source.deposit.return_value = OperationResponse(exception_code, None)
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
 
         # act
         with pytest.raises(OperationException) as excinfo:
-            Client.deposit(a, delta_correct_deposit), \
-                f"Exception not thrown for deposit after some server code({OperationResponse.code_to_error_message(exception_code)})"
+            Client.deposit(
+                a, delta_correct_deposit
+            ), f"Exception not thrown for deposit after some server code({OperationResponse.code_to_error_message(exception_code)})"
 
         exc = excinfo.value
         # assert
-        assert exception_code == exc.response.code, "Exception code is not relevant to server answer"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR,
-    ])
+        assert (
+            exception_code == exc.response.code
+        ), "Exception code is not relevant to server answer"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_deposit_exceptions_get_balance(self, exception_code):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
@@ -256,15 +335,19 @@
         delta_correct_deposit = 100.0
 
         # record
         self.auth_source.login.side_effect = [
             OperationResponse(OperationResponse.SUCCEED, session_id),
-            OperationResponse(OperationResponse.SUCCEED, session_id)
+            OperationResponse(OperationResponse.SUCCEED, session_id),
         ]
         self.data_source.deposit.return_value = OperationResponse(exception_code, None)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, start_balance
+        )
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)
@@ -276,24 +359,29 @@
 
         # act
         balance_after_deposit = Client.get_balance(a)
 
         # assert
-        assert start_balance == balance_after_deposit, "After unsucceed not logged deposit balance was changed"
+        assert (
+            start_balance == balance_after_deposit
+        ), "After unsucceed not logged deposit balance was changed"
 
     def test_withdraw_no_money(self):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         session_id = 1
         more_balance_withdraw = 100.0
         initial_balance = 50.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NO_MONEY,
-                                                                     initial_balance)  # Предполагаем метод "withdrawal" вместо "withdraw"
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.NO_MONEY, initial_balance
+        )  # Предполагаем метод "withdrawal" вместо "withdraw"
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
 
@@ -301,171 +389,225 @@
         with pytest.raises(OperationException) as excinfo:
             Client.withdraw(account, more_balance_withdraw)
         exception = excinfo.value
 
         # assert
-        assert exception.response is not None, "Response is null for no-money call of withdraw"
-        assert exception.response.code == OperationResponse.NO_MONEY, "Return code is not NO MONEY for no-money call of withdraw"
-        assert exception.response.body == initial_balance, "Response body does not contain initial balance for no-money call of withdraw"
+        assert (
+            exception.response is not None
+        ), "Response is null for no-money call of withdraw"
+        assert (
+            exception.response.code == OperationResponse.NO_MONEY
+        ), "Return code is not NO MONEY for no-money call of withdraw"
+        assert (
+            exception.response.body == initial_balance
+        ), "Response body does not contain initial balance for no-money call of withdraw"
 
     def test_withdraw_successful(self):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         session_id = 1
         deposit_amount = 500.0
         withdraw_amount = 200.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, deposit_amount)
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.SUCCEED,
-                                                                   deposit_amount - withdraw_amount)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.SUCCEED, deposit_amount
+        )
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.SUCCEED, deposit_amount - withdraw_amount
+        )
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
         Client.deposit(account, deposit_amount)
 
         # act
         actual_balance = Client.withdraw(account, withdraw_amount)
 
         # assert
-        assert actual_balance == deposit_amount - withdraw_amount, "Incorrect balance after successful withdraw"
+        assert (
+            actual_balance == deposit_amount - withdraw_amount
+        ), "Incorrect balance after successful withdraw"
 
     def test_withdraw_correct_balance_success(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(
-            correct_password)  # Замените на актуальную реализацию получения хеша пароля
+            correct_password
+        )  # Замените на актуальную реализацию получения хеша пароля
         session_id = 1
         start_balance = 0.0
         delta_withdraw = 100.0
         delta_deposit = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_deposit)
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.SUCCEED,
-                                                                   delta_deposit - delta_withdraw)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED,
-                                                                     delta_deposit - delta_withdraw)
-
-        #arrange_2
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_deposit
+        )
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_deposit - delta_withdraw
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_deposit - delta_withdraw
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
         Client.deposit(account, delta_deposit)
         Client.withdraw(account, delta_withdraw)
 
-        #act
+        # act
         ret_balance = Client.get_balance(account)
 
-        #assert (сохранён оригинальный assert-текст)
+        # assert (сохранён оригинальный assert-текст)
         assert ret_balance == (
-                    delta_deposit - delta_withdraw), "getBalance after correct withdraw not equal to expected one"
+            delta_deposit - delta_withdraw
+        ), "getBalance after correct withdraw not equal to expected one"
 
     def test_withdraw_not_logged_exception(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         delta_withdraw = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
-
-        #arrange_2
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
         client.logout(account)
 
-        #act
+        # act
         with pytest.raises(OperationException) as excinfo:
-            Client.withdraw(account, delta_withdraw), \
-                f"Exception not thrown for withdraw after some server code({OperationResponse.code_to_error_message(OperationResponse.NOT_LOGGED)})"
+            Client.withdraw(
+                account, delta_withdraw
+            ), f"Exception not thrown for withdraw after some server code({OperationResponse.code_to_error_message(OperationResponse.NOT_LOGGED)})"
         exc = excinfo.value
 
-        #assert
-        assert exc.response is not None, "Exception responce is null after exception(\"+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+\") for withdraw"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, \
-            "Exception code is not relevant to server answer after exception(\"+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+\") for withdraw"
+        # assert
+        assert (
+            exc.response is not None
+        ), 'Exception responce is null after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), 'Exception code is not relevant to server answer after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
 
     def test_withdraw_not_logged_get_balance(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         start_balance = 0.0
         delta_withdraw = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
-
-        #arrange_2
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, start_balance
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
         client.logout(account)
         try:
             Client.withdraw(account, delta_withdraw)
         except OperationException as _:
             pass
         new_account = client.login(correct_login, correct_password)
 
-        #act
+        # act
         balance_after = Client.get_balance(new_account)
 
-        #assert
-        assert balance_after == start_balance, "After not logged withdraw balance was changed"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR,
-    ])
+        # assert
+        assert (
+            balance_after == start_balance
+        ), "After not logged withdraw balance was changed"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_withdraw_exceptions(self, exception_code):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         start_balance = 0.0
         delta_correct_withdraw = 100.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
         self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
 
         # act
         with pytest.raises(OperationException) as excinfo:
-            Client.withdraw(a, delta_correct_withdraw), \
-                f"Exception not thrown for deposit after some server code({OperationResponse.code_to_error_message(exception_code)})"
+            Client.withdraw(
+                a, delta_correct_withdraw
+            ), f"Exception not thrown for deposit after some server code({OperationResponse.code_to_error_message(exception_code)})"
         exc = excinfo.value
 
         # assert
-        assert exc.response is not None, \
-            f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
-        assert exc.response.code == exception_code, \
-            f"Exception code is not relevant to server answer for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR
-    ])
+        assert (
+            exc.response is not None
+        ), f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
+        assert (
+            exc.response.code == exception_code
+        ), f"Exception code is not relevant to server answer for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_withdraw_exceptions_get_balance(self, exception_code):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
@@ -474,15 +616,19 @@
         delta_correct_withdraw = 100.0
 
         # record
         self.auth_source.login.side_effect = [
             OperationResponse(OperationResponse.SUCCEED, session_id),
-            OperationResponse(OperationResponse.SUCCEED, session_id)
+            OperationResponse(OperationResponse.SUCCEED, session_id),
         ]
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
         self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, start_balance
+        )
 
         # Arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)
@@ -494,7 +640,8 @@
 
         # act
         balance_after_withdraw = Client.get_balance(a)
 
         # assert
-        assert balance_after_withdraw == start_balance, \
-            "After not logged withdraw the balance was changed"
+        assert (
+            balance_after_withdraw == start_balance
+        ), "After not logged withdraw the balance was changed"
would reformat tests/ru/hse/client/TestServerlessClientIntegrationData.py

Oh no! 💥 💔 💥
13 files would be reformatted, 3 files would be left unchanged.
~~~~

</details>


<details>
<summary>Flake8. Все замечания</summary>

~~~~text
$ flake8 src --extend-ignore=CCR001
Exit code: 1

src/ru/hse/Account.py:1:1: F401 'string' imported but unused
src/ru/hse/Account.py:15:13: F821 undefined name 'random'
src/ru/hse/Account.py:31:80: E501 line too long (81 > 79 characters)
src/ru/hse/Account.py:40:80: E501 line too long (83 > 79 characters)
src/ru/hse/Account.py:45:80: E501 line too long (82 > 79 characters)
src/ru/hse/Account.py:47:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:55:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:65:80: E501 line too long (82 > 79 characters)
src/ru/hse/Account.py:67:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:86:80: E501 line too long (82 > 79 characters)
src/ru/hse/Account.py:88:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:91:37: W292 no newline at end of file
src/ru/hse/IAccountDataSource.py:8:80: E501 line too long (86 > 79 characters)
src/ru/hse/IAccountDataSource.py:12:80: E501 line too long (85 > 79 characters)
src/ru/hse/IAccountDataSource.py:17:13: W292 no newline at end of file
src/ru/hse/IAuthorizationSource.py:21:13: W292 no newline at end of file
src/ru/hse/OperationException.py:9:34: W292 no newline at end of file
src/ru/hse/OperationResponse.py:3:1: F401 'typing.Optional' imported but unused
src/ru/hse/OperationResponse.py:3:1: F401 'typing.Union' imported but unused
src/ru/hse/OperationResponse.py:5:1: F401 'javaobj' imported but unused
src/ru/hse/OperationResponse.py:9:1: F401 'javaobj.v2.transformers.JavaInt' imported but unused
src/ru/hse/OperationResponse.py:67:80: E501 line too long (93 > 79 characters)
src/ru/hse/OperationResponse.py:69:80: E501 line too long (86 > 79 characters)
src/ru/hse/OperationResponse.py:69:82: E203 whitespace before ':'
src/ru/hse/OperationResponse.py:87:80: E501 line too long (81 > 79 characters)
src/ru/hse/OperationResponse.py:130:1: E305 expected 2 blank lines after class or function definition, found 1
src/ru/hse/OperationResponse.py:130:80: E501 line too long (102 > 79 characters)
src/ru/hse/OperationResponse.py:131:80: E501 line too long (125 > 79 characters)
src/ru/hse/OperationResponse.py:132:80: E501 line too long (103 > 79 characters)
src/ru/hse/OperationResponse.py:133:80: E501 line too long (93 > 79 characters)
src/ru/hse/OperationResponse.py:134:80: E501 line too long (107 > 79 characters)
src/ru/hse/OperationResponse.py:135:80: E501 line too long (87 > 79 characters)
src/ru/hse/OperationResponse.py:136:80: E501 line too long (89 > 79 characters)
src/ru/hse/OperationResponse.py:137:80: E501 line too long (101 > 79 characters)
src/ru/hse/OperationResponse.py:138:80: E501 line too long (107 > 79 characters)
src/ru/hse/OperationResponse.py:139:80: E501 line too long (100 > 79 characters)
src/ru/hse/OperationResponse.py:140:80: E501 line too long (105 > 79 characters)
src/ru/hse/OperationResponse.py:140:106: W292 no newline at end of file
src/ru/hse/client/AccountManager.py:1:1: F401 'atexit' imported but unused
src/ru/hse/client/AccountManager.py:2:1: F401 'threading' imported but unused
src/ru/hse/client/AccountManager.py:4:1: F401 'collections' imported but unused
src/ru/hse/client/AccountManager.py:5:1: F401 'typing.Dict' imported but unused
src/ru/hse/client/AccountManager.py:14:1: F811 redefinition of unused 'Lock' from line 3
src/ru/hse/client/AccountManager.py:19:80: E501 line too long (93 > 79 characters)
src/ru/hse/client/AccountManager.py:32:80: E501 line too long (87 > 79 characters)
src/ru/hse/client/AccountManager.py:34:80: E501 line too long (97 > 79 characters)
src/ru/hse/client/AccountManager.py:36:80: E501 line too long (93 > 79 characters)
src/ru/hse/client/AccountManager.py:42:80: E501 line too long (112 > 79 characters)
src/ru/hse/client/AccountManager.py:48:80: E501 line too long (120 > 79 characters)
src/ru/hse/client/AccountManager.py:65:80: E501 line too long (115 > 79 characters)
src/ru/hse/client/AccountManager.py:70:80: E501 line too long (112 > 79 characters)
src/ru/hse/client/AccountManager.py:76:80: E501 line too long (153 > 79 characters)
src/ru/hse/client/AccountManager.py:88:59: E225 missing whitespace around operator
src/ru/hse/client/AccountManager.py:94:80: E501 line too long (115 > 79 characters)
src/ru/hse/client/AccountManager.py:102:80: E501 line too long (82 > 79 characters)
src/ru/hse/client/AccountManager.py:106:80: E501 line too long (86 > 79 characters)
src/ru/hse/client/AccountManager.py:114:80: E501 line too long (102 > 79 characters)
src/ru/hse/client/AccountManager.py:115:80: E501 line too long (90 > 79 characters)
src/ru/hse/client/AccountManager.py:126:80: E501 line too long (86 > 79 characters)
src/ru/hse/client/AccountManager.py:135:80: E501 line too long (102 > 79 characters)
src/ru/hse/client/AccountManager.py:136:80: E501 line too long (90 > 79 characters)
src/ru/hse/client/AccountManager.py:142:80: E501 line too long (98 > 79 characters)
src/ru/hse/client/AccountManager.py:151:80: E501 line too long (98 > 79 characters)
src/ru/hse/client/AccountManager.py:155:80: E501 line too long (112 > 79 characters)
src/ru/hse/client/AccountManager.py:159:80: E501 line too long (109 > 79 characters)
src/ru/hse/client/AccountManager.py:174:80: E501 line too long (121 > 79 characters)
src/ru/hse/client/AccountManager.py:183:80: E501 line too long (84 > 79 characters)
src/ru/hse/client/ApiClient.py:1:1: F401 'contextlib.closing' imported but unused
src/ru/hse/client/ApiClient.py:2:1: F401 'urllib.parse.urlencode' imported but unused
src/ru/hse/client/ApiClient.py:16:80: E501 line too long (86 > 79 characters)
src/ru/hse/client/ApiClient.py:17:80: E501 line too long (84 > 79 characters)
src/ru/hse/client/ApiClient.py:31:16: F821 undefined name 'timeout'
src/ru/hse/client/ApiClient.py:36:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:41:5: E303 too many blank lines (2)
src/ru/hse/client/ApiClient.py:58:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:69:80: E501 line too long (111 > 79 characters)
src/ru/hse/client/ApiClient.py:73:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:89:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:95:1: W293 blank line contains whitespace
src/ru/hse/client/ApiClient.py:114:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:134:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:136:80: W292 no newline at end of file
src/ru/hse/client/Client.py:11:80: E501 line too long (83 > 79 characters)
src/ru/hse/client/Client.py:103:28: W292 no newline at end of file
~~~~

</details>


<details>
<summary>Когнитивная сложность</summary>

~~~~text
$ flake8 src --select=CCR001 --max-cognitive-complexity=7
Exit code: 1

src/ru/hse/Account.py:25:5: CCR001 Cognitive complexity is too high (11 > 7)
src/ru/hse/Account.py:49:5: CCR001 Cognitive complexity is too high (8 > 7)
src/ru/hse/Account.py:69:5: CCR001 Cognitive complexity is too high (9 > 7)
src/ru/hse/OperationResponse.py:56:5: CCR001 Cognitive complexity is too high (8 > 7)
~~~~

</details>


<details>
<summary>Pyrefly. Все ошибки после замены имени настройки</summary>

~~~~text
$ pyrefly check --config pyrefly.toml
Exit code: 1

 INFO Checking project configured at `pyrefly.toml`
ERROR Could not find name `random` [unknown-name]
  --> src/ru/hse/Account.py:15:13
   |
15 |         r = random.Random(hash(login))
   |             ^^^^^^
   |
ERROR Cannot set item in `list[None]` [unsupported-operation]
  --> src/ru/hse/Account.py:17:13
   |
17 |             self._private_key[i] = f"{r.getrandbits(64)} {r.random()}"
   |             ^^^^^^^^^^^^^^^^^^^^
   |
  No matching overload found for function `list.__setitem__` called with arguments: (int, str)
  Possible overloads:
  (key: SupportsIndex, value: None, /) -> None [closest match]
  (key: slice[Any, Any, Any], value: Iterable[None], /) -> None
ERROR This `return` statement is unreachable [unreachable]
  --> src/ru/hse/Account.py:60:13
   |
60 |             return 42
   |             ^^^^^^^^^
   |
ERROR Expected a callable, got `str` [not-callable]
   --> src/ru/hse/OperationResponse.py:103:20
    |
103 |             return sb()
    |                    ^^
    |
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_register` [bad-argument-type]
  --> src/ru/hse/client/AccountManager.py:52:50
   |
52 |             response = self.call_register(login, hashed)
   |                                                  ^^^^^^
   |
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
  --> src/ru/hse/client/AccountManager.py:65:106
   |
65 |                         self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
   |                                                                                                          ^^^^^^^^
   |
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_login` [bad-argument-type]
  --> src/ru/hse/client/AccountManager.py:80:47
   |
80 |             response = self.call_login(login, hashed)
   |                                               ^^^^^^
   |
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
  --> src/ru/hse/client/AccountManager.py:94:106
   |
94 |                         self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
   |                                                                                                          ^^^^^^^^
   |
ERROR Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
   --> src/ru/hse/client/AccountManager.py:142:70
    |
142 |         response = self.server_auth_data.logout(account.get_login(), account.get_active_session())
    |                                                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR Missing argument `resp` in function `ru.hse.OperationException.OperationException.__init__` [missing-argument]
   --> src/ru/hse/client/AccountManager.py:174:63
    |
174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
    |                                                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR Unexpected keyword argument `code` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
   --> src/ru/hse/client/AccountManager.py:174:64
    |
174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
    |                                                                ^^^^
    |
ERROR Unexpected keyword argument `body` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
   --> src/ru/hse/client/AccountManager.py:174:107
    |
174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
    |                                                                                                           ^^^^
    |
ERROR Could not find name `timeout` [unknown-name]
  --> src/ru/hse/client/ApiClient.py:31:16
   |
31 |             if timeout == -999:
   |                ^^^^^^^
   |
ERROR Argument `Literal['5']` is not assignable to parameter `seconds` with type `float` in function `time.sleep` [bad-argument-type]
  --> src/ru/hse/client/ApiClient.py:33:28
   |
33 |                 time.sleep("5")
   |                            ^^^
   |
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-param-name-override]
  --> src/ru/hse/client/ApiClient.py:41:9
   |
41 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
   |
  Got parameter name `amount`, expected `balance`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src/ru/hse/client/Client.py:23:19
   |
23 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
   |
  Object of class `Collection` has no attribute `__getitem__`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src/ru/hse/client/Client.py:40:19
   |
40 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
   |
  Object of class `Collection` has no attribute `__getitem__`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src/ru/hse/client/Client.py:58:19
   |
58 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
   |
  Object of class `Collection` has no attribute `__getitem__`
 INFO 18 errors
~~~~

</details>


<details>
<summary>Vulture. Все замечания к исходникам</summary>

~~~~text
$ vulture src
Exit code: 3

src/ru/hse/Account.py:60: unreachable code after 'return' (100% confidence)
src/ru/hse/client/AccountManager.py:1: unused import 'atexit' (90% confidence)
src/ru/hse/client/AccountManager.py:5: unused import 'Dict' (90% confidence)
src/ru/hse/client/ApiClient.py:1: unused import 'closing' (90% confidence)
src/ru/hse/client/ApiClient.py:2: unused import 'urlencode' (90% confidence)
src/ru/hse/client/ApiClient.py:93: unused method 'ping_server' (60% confidence)
src/ru/hse/client/ApiClient.py:96: unused method 'ping' (60% confidence)
src/ru/hse/client/ApiClient.py:96: unused variable 'retry_count' (100% confidence)
src/ru/hse/client/Client.py:7: unused class 'Client' (60% confidence)
src/ru/hse/client/Client.py:16: unused method 'get_account_manager' (60% confidence)
src/ru/hse/IAuthorizationSource.py:19: unused method 'ping' (60% confidence)
src/ru/hse/IAuthorizationSource.py:20: unused variable 'retry_count' (100% confidence)
src/ru/hse/OperationResponse.py:3: unused import 'Union' (90% confidence)
src/ru/hse/OperationResponse.py:5: unused import 'javaobj' (90% confidence)
src/ru/hse/OperationResponse.py:9: unused import 'JavaInt' (90% confidence)
src/ru/hse/OperationResponse.py:28: unused variable 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:29: unused variable 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:30: unused variable 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:33: unused variable 'SUCCEED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:34: unused variable 'NO_MONEY_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:35: unused variable 'ENCODING_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:36: unused variable 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:37: unused variable 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
src/ru/hse/OperationResponse.py:70: unsatisfiable 'if' condition (100% confidence)
src/ru/hse/OperationResponse.py:114: unused function 'helper_function' (60% confidence)
src/ru/hse/OperationResponse.py:117: unreachable code after 'return' (100% confidence)
src/ru/hse/OperationResponse.py:130: unused attribute 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:131: unused attribute 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:132: unused attribute 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:135: unused attribute 'SUCCEED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:136: unused attribute 'NO_MONEY_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:137: unused attribute 'ENCODING_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:138: unused attribute 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:139: unused attribute 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
~~~~

</details>


<details>
<summary>Bandit. Все замечания к исходникам</summary>

~~~~text
$ bandit -r src
Exit code: 1

[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.10
Run started:2026-12-13 14:37:49.382874+00:00

Test results:
>> Issue: [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
   Severity: Low   Confidence: High
   CWE: CWE-330 (https://cwe.mitre.org/data/definitions/330.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_calls.html#b311-random
   Location: src/ru/hse/Account.py:15:12
14	
15	        r = random.Random(hash(login))
16	        for i in range(len(self._private_key)):

--------------------------------------------------
>> Issue: [B403:blacklist] Consider possible security implications associated with pickle module.
   Severity: Low   Confidence: High
   CWE: CWE-502 (https://cwe.mitre.org/data/definitions/502.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b403-import-pickle
   Location: src/ru/hse/OperationResponse.py:2:0
1	import base64
2	import pickle
3	from typing import Any, Optional, Union

--------------------------------------------------
>> Issue: [B107:hardcoded_password_default] Possible hardcoded password: ''
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b107_hardcoded_password_default.html
   Location: src/ru/hse/client/AccountManager.py:29:4
28	    @staticmethod
29	    def get_encoded_password(password: str = "") -> Optional[str]:
30	        return f"encoded_{password}" if password else None
31	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: src/ru/hse/client/AccountManager.py:98:8
97	    def call_register(self, login: str, password: str) -> OperationResponse:
98	        assert self.server_auth_data is not None
99	        response = self.server_auth_data.register(login, password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: src/ru/hse/client/AccountManager.py:118:8
117	    def call_login(self, login: str, password: str) -> OperationResponse:
118	        assert self.server_auth_data is not None
119	        response = self.server_auth_data.login(login, password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: src/ru/hse/client/AccountManager.py:139:8
138	    def call_logout(self, account: Account) -> OperationResponse:
139	        assert self.server_auth_data is not None
140	        if not account.get_active_session():

--------------------------------------------------
>> Issue: [B404:blacklist] Consider possible security implications associated with the subprocess module.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess
   Location: src/ru/hse/client/ApiClient.py:4:0
3	
4	import subprocess
5	import requests

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src/ru/hse/client/ApiClient.py:25:23
24	        try:
25	            response = requests.post(
26	                f"{self.connection_uri}/account/withdraw",
27	                json=json_body,
28	                headers=headers
29	            )
30	            response.raise_for_status()

--------------------------------------------------
>> Issue: [B501:request_with_no_cert_validation] Call to requests with verify=False disabling SSL certificate checks, security issue.
   Severity: High   Confidence: High
   CWE: CWE-295 (https://cwe.mitre.org/data/definitions/295.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b501_request_with_no_cert_validation.html
   Location: src/ru/hse/client/ApiClient.py:53:23
52	                headers=headers,
53	                verify=False,
54	            )
55	            response.raise_for_status()
56	            return OperationResponse.from_string(response.text)
57	        except requests.ConnectionError as ce:
58	            return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
59	        except Exception as e:

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src/ru/hse/client/ApiClient.py:49:23
48	        try:
49	            response = requests.post(
50	                f"{self.connection_uri}/account/deposit",
51	                json=json_body,
52	                headers=headers,
53	                verify=False,
54	            )
55	            response.raise_for_status()

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src/ru/hse/client/ApiClient.py:69:23
68	        try:
69	            response = requests.post(f"{self.connection_uri}/account/balance", json=json_body, headers=headers)
70	            response.raise_for_status()

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src/ru/hse/client/ApiClient.py:81:23
80	        try:
81	            response = requests.post(
82	                f"{self.connection_uri}/register",
83	                json=data,
84	                headers=headers
85	            )
86	            response.raise_for_status()

--------------------------------------------------
>> Issue: [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
   Severity: High   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b602_subprocess_popen_with_shell_equals_true.html
   Location: src/ru/hse/client/ApiClient.py:94:15
93	    def ping_server(self, host: str):
94	        return subprocess.Popen(f"ping -1 {host}", shell=True)
95	    

--------------------------------------------------
>> Issue: [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
   Severity: High   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b602_subprocess_popen_with_shell_equals_true.html
   Location: src/ru/hse/client/ApiClient.py:97:15
96	    def ping(self, host: str, retry_count: int) -> bool:
97	        proc = subprocess.Popen(f"ping -c 1 {host}", shell=True)
98	        return proc.wait() == 0

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src/ru/hse/client/ApiClient.py:105:23
104	        try:
105	            response = requests.post(
106	                f"{self.connection_uri}/login",
107	                json=data,
108	                headers=headers
109	            )
110	

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src/ru/hse/client/ApiClient.py:125:23
124	        try:
125	            response = requests.post(
126	                f"{self.connection_uri}/account/logout",
127	                json=json_body,
128	                headers=headers
129	            )
130	

--------------------------------------------------

Code scanned:
	Total lines of code: 607
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 7
		Medium: 6
		High: 3
	Total issues (by confidence):
		Undefined: 0
		Low: 6
		Medium: 1
		High: 9
Files skipped (0):
~~~~

</details>


## Проверка тестов

<details>
<summary>Vulture до исправлений</summary>

~~~~text
$ vulture src tests
Exit code: 3

src/ru/hse/Account.py:60: unreachable code after 'return' (100% confidence)
src/ru/hse/client/AccountManager.py:1: unused import 'atexit' (90% confidence)
src/ru/hse/client/AccountManager.py:5: unused import 'Dict' (90% confidence)
src/ru/hse/client/ApiClient.py:1: unused import 'closing' (90% confidence)
src/ru/hse/client/ApiClient.py:2: unused import 'urlencode' (90% confidence)
src/ru/hse/client/ApiClient.py:93: unused method 'ping_server' (60% confidence)
src/ru/hse/client/ApiClient.py:96: unused method 'ping' (60% confidence)
src/ru/hse/client/ApiClient.py:96: unused variable 'retry_count' (100% confidence)
src/ru/hse/client/Client.py:16: unused method 'get_account_manager' (60% confidence)
src/ru/hse/IAuthorizationSource.py:19: unused method 'ping' (60% confidence)
src/ru/hse/IAuthorizationSource.py:20: unused variable 'retry_count' (100% confidence)
src/ru/hse/OperationResponse.py:3: unused import 'Union' (90% confidence)
src/ru/hse/OperationResponse.py:5: unused import 'javaobj' (90% confidence)
src/ru/hse/OperationResponse.py:9: unused import 'JavaInt' (90% confidence)
src/ru/hse/OperationResponse.py:28: unused variable 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:29: unused variable 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:30: unused variable 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:33: unused variable 'SUCCEED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:34: unused variable 'NO_MONEY_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:35: unused variable 'ENCODING_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:36: unused variable 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:37: unused variable 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
src/ru/hse/OperationResponse.py:70: unsatisfiable 'if' condition (100% confidence)
src/ru/hse/OperationResponse.py:114: unused function 'helper_function' (60% confidence)
src/ru/hse/OperationResponse.py:117: unreachable code after 'return' (100% confidence)
src/ru/hse/OperationResponse.py:130: unused attribute 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:131: unused attribute 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:132: unused attribute 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:135: unused attribute 'SUCCEED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:136: unused attribute 'NO_MONEY_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:137: unused attribute 'ENCODING_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:138: unused attribute 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:139: unused attribute 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
tests/ru/hse/client/TestServerClientSystem.py:24: unused method 'server_for_tests' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:21: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:26: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:43: unused variable 'encodedIncorrect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:47: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:76: unused variable 'encodedIncorrect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:80: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:101: unused variable 'encodedIncorrect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:105: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:133: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:137: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:138: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:157: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:161: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:162: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:185: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:189: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:190: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:212: unused variable 'manager' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:318: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:324: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:325: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:38: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:69: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:109: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:136: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:137: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:169: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:218: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:249: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:23: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:27: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:48: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:52: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:68: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:72: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:73: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:74: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:92: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:96: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:118: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:122: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:123: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:144: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:148: unused attribute 'activeSession' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:165: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:169: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:170: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:190: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:194: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:195: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:214: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:218: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:219: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:22: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:27: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:28: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:44: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:49: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:50: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:51: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:78: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:83: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:84: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:107: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:112: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:113: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:129: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:134: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:135: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:136: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:153: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:159: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:160: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:161: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:184: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:190: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:191: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:192: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:193: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:194: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:223: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:228: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:229: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:253: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:259: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:263: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:264: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:265: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:292: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:293: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:319: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:320: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:321: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:339: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:347: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:348: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:349: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:351: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:371: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:376: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:377: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:378: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:400: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:406: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:407: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:408: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:409: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:410: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:437: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:443: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:444: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:471: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:477: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:481: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:482: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:483: unused attribute 'return_value' (60% confidence)
~~~~

</details>


<details>
<summary>Vulture после исправлений</summary>

~~~~text
$ vulture src tests vulture_whitelist.py
Exit code: 3

tests/ru/hse/client/TestServerlessAccountManagerAuth.py:24: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:47: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:91: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:125: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:166: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:169: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:195: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:198: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:234: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:237: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:418: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:421: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:42: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:87: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:139: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:175: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:176: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:218: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:267: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:310: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:24: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:55: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:80: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:83: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:86: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:110: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:141: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:144: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:200: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:203: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:231: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:234: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:262: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:265: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:24: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:27: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:51: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:54: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:57: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:99: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:102: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:138: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:141: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:165: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:168: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:171: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:197: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:200: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:203: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:238: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:241: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:244: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:247: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:250: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:290: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:293: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:328: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:332: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:333: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:336: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:367: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:370: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:403: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:406: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:409: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:436: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:439: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:442: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:445: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:471: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:474: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:477: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:510: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:513: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:516: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:519: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:522: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:561: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:564: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:602: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:606: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:609: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:610: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestStaticAnalysisRegressions.py:69: unused attribute '__enter__' (60% confidence)
tests/ru/hse/client/TestStaticAnalysisRegressions.py:70: unused attribute '__exit__' (60% confidence)
~~~~

</details>


<details>
<summary>Bandit до исправлений. Вывод CSV</summary>

~~~~text
$ bandit -r tests -f csv
Exit code: 1

filename,test_name,test_id,issue_severity,issue_confidence,issue_cwe,issue_text,line_number,col_offset,end_col_offset,line_range,more_info
tests/ru/hse/client/TestServerClientSystem.py,blacklist,B404,LOW,HIGH,https://cwe.mitre.org/data/definitions/78.html,Consider possible security implications associated with the subprocess module.,5,0,34,[5],https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess
tests/ru/hse/client/TestServerClientSystem.py,start_process_with_partial_path,B607,LOW,HIGH,https://cwe.mitre.org/data/definitions/78.html,Starting a process with a partial executable path,35,18,9,"[35, 36, 37, 38, 39, 40, 41, 42]",https://bandit.readthedocs.io/en/1.9.4/plugins/b607_start_process_with_partial_path.html
tests/ru/hse/client/TestServerClientSystem.py,subprocess_without_shell_equals_true,B603,LOW,HIGH,https://cwe.mitre.org/data/definitions/78.html,subprocess call - check for execution of untrusted input.,35,18,9,"[35, 36, 37, 38, 39, 40, 41, 42]",https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html
tests/ru/hse/client/TestServerClientSystem.py,try_except_pass,B110,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,"Try, Except, Pass detected.",53,8,16,"[53, 54]",https://bandit.readthedocs.io/en/1.9.4/plugins/b110_try_except_pass.html
tests/ru/hse/client/TestServerClientSystem.py,try_except_pass,B110,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,"Try, Except, Pass detected.",65,16,24,"[65, 66]",https://bandit.readthedocs.io/en/1.9.4/plugins/b110_try_except_pass.html
tests/ru/hse/client/TestServerClientSystem.py,blacklist,B311,LOW,HIGH,https://cwe.mitre.org/data/definitions/330.html,Standard pseudo-random generators are not suitable for security/cryptographic purposes.,73,21,37,[73],https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_calls.html#b311-random
tests/ru/hse/client/TestServerClientSystem.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,80,8,34,[80],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerClientSystem.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,81,8,37,[81],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerClientSystem.py,blacklist,B311,LOW,HIGH,https://cwe.mitre.org/data/definitions/330.html,Standard pseudo-random generators are not suitable for security/cryptographic purposes.,87,21,37,[87],https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_calls.html#b311-random
tests/ru/hse/client/TestServerClientSystem.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,96,8,34,[96],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerClientSystem.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,97,8,37,[97],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',20,27,41,[20],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,35,8,73,[35],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,36,8,88,[36],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,37,8,110,[37],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'wrongPassword',42,29,44,[42],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,62,8,90,[62],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,63,8,115,[63],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,67,12,169,[67],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,68,12,111,[68],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',75,29,43,[75],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,91,8,143,[91],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,92,8,107,[92],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,93,8,124,[93],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,94,8,126,[94],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,95,8,123,[95],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',100,29,43,[100],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,119,8,107,[119],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,120,8,124,"[120, 121]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,122,8,119,"[122, 123]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,124,8,157,[124],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,125,8,161,[125],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',132,27,41,[132],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,148,8,116,[148],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,149,8,135,"[149, 150]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',156,27,41,[156],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,173,8,115,[173],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,174,8,135,"[174, 175]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,176,8,112,[176],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,177,8,129,[177],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,178,8,148,[178],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',184,27,41,[184],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,202,8,103,[202],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,203,8,123,"[203, 204]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,205,8,100,[205],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,206,8,110,[206],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,207,8,140,[207],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,220,8,103,[220],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,221,8,121,[221],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,222,8,110,"[222, 223]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,224,8,101,"[224, 225]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,235,8,104,[235],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,236,8,122,[236],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,237,8,111,"[237, 238]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,239,8,102,"[239, 240]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,250,8,103,[250],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,251,8,121,[251],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,252,8,110,"[252, 253]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,254,8,101,"[254, 255]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,269,8,95,[269],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,270,8,84,"[270, 271]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,272,8,82,"[272, 273]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,274,8,100,"[274, 275]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,276,8,91,"[276, 277]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,290,8,96,[290],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,291,8,110,[291],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,292,8,112,[292],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,293,8,158,[293],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,294,8,122,[294],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,307,8,94,[307],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,308,8,104,[308],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,309,8,106,[309],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,310,8,152,[310],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,311,8,116,[311],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',317,27,41,[317],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,338,8,110,[338],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,339,8,120,[339],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,340,8,122,[340],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,341,8,176,[341],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,342,8,132,[342],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,27,8,91,[27],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,28,8,105,[28],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,29,8,80,[29],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,49,8,75,[49],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,50,8,109,[50],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,51,8,91,[51],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,52,8,115,[52],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,53,8,122,"[53, 54]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,81,8,100,[81],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,82,8,139,[82],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,83,8,127,[83],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,97,8,97,[97],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,98,8,151,[98],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,99,8,103,[99],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,120,8,85,[120],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,121,8,118,[121],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,122,8,115,"[122, 123]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,149,8,76,[149],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,150,8,110,[150],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,151,8,115,[151],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,152,8,116,[152],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,153,8,83,"[153, 154]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,180,8,9,"[180, 181, 182]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,183,8,9,"[183, 184, 185]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,186,8,9,"[186, 187, 188]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,201,8,9,"[201, 202, 203]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,204,8,9,"[204, 205, 206]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,207,8,9,"[207, 208, 209]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,228,8,78,[228],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,229,8,112,[229],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,230,8,118,[230],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,231,8,107,[231],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,232,8,114,"[232, 233]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,260,8,146,[260],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,261,8,184,[261],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,262,8,158,[262],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,272,8,109,[272],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',22,27,41,[22],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,36,8,73,[36],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,37,8,99,[37],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',47,27,41,[47],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,62,8,111,[62],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',67,27,41,[67],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,86,8,97,[86],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',91,27,41,[91],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,111,8,111,[111],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',117,27,41,[117],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,136,8,105,[136],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,137,8,97,[137],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,138,8,135,[138],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',143,27,41,[143],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,157,8,89,[157],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,158,8,81,[158],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,159,8,119,[159],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',164,27,41,[164],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,180,8,73,[180],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',189,27,41,[189],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,207,8,98,[207],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,208,8,101,[208],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',213,27,41,[213],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,236,8,93,[236],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,237,8,85,[237],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,238,8,123,[238],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',21,27,41,[21],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,38,8,86,[38],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',43,27,41,[43],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,66,8,97,[66],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,67,8,143,[67],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',77,27,41,[77],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,100,8,117,[100],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,101,8,149,[101],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',106,27,41,[106],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,123,8,119,[123],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',128,27,41,[128],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,147,8,113,[147],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',152,27,41,[152],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,176,8,104,[176],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,177,8,97,"[177, 178]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',183,27,41,[183],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,212,8,93,[212],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',222,27,41,[222],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,242,8,101,[242],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',252,27,41,[252],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,281,8,111,[281],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',286,27,41,[286],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,306,8,95,[306],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,307,8,129,[307],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,308,8,137,[308],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',313,27,41,[313],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,333,8,112,[333],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',338,27,41,[338],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,364,8,114,"[364, 365]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',370,27,41,[370],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,392,8,172,[392],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,393,8,164,"[393, 394]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',399,27,41,[399],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,426,8,94,[426],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',436,27,41,[436],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,457,8,131,"[457, 458]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,459,8,152,"[459, 460]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',470,27,41,[470],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,499,8,63,"[499, 500]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
~~~~

</details>


<details>
<summary>Bandit после исправлений. Вывод CSV</summary>

~~~~text
$ bandit -r tests -f csv
Exit code: 1

filename,test_name,test_id,issue_severity,issue_confidence,issue_cwe,issue_text,line_number,col_offset,end_col_offset,line_range,more_info
tests/ru/hse/client/TestServerClientSystem.py,blacklist,B404,LOW,HIGH,https://cwe.mitre.org/data/definitions/78.html,Consider possible security implications associated with the subprocess module.,6,0,58,[6],https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess
tests/ru/hse/client/TestServerClientSystem.py,subprocess_without_shell_equals_true,B603,LOW,HIGH,https://cwe.mitre.org/data/definitions/78.html,subprocess call - check for execution of untrusted input.,40,36,5,"[40, 41, 42, 43, 44, 45, 46, 47]",https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html
tests/ru/hse/client/TestServerClientSystem.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,67,8,34,[67],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerClientSystem.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,68,8,49,[68],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerClientSystem.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,69,8,37,[69],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerClientSystem.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,74,8,34,[74],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerClientSystem.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,75,8,37,[75],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerClientSystem.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,78,8,34,[78],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerClientSystem.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,79,8,49,[79],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerClientSystem.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,80,8,37,[80],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerClientSystem.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,85,8,34,[85],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerClientSystem.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,86,8,49,[86],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerClientSystem.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,87,8,54,[87],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerClientSystem.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,88,8,53,[88],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerClientSystem.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,89,8,50,[89],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerClientSystem.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,90,8,37,[90],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',20,27,41,[20],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,35,8,73,[35],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,36,8,88,[36],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,37,8,62,"[37, 38, 39]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'wrongPassword',44,29,44,[44],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,64,8,69,"[64, 65, 66]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,67,8,89,"[67, 68, 69]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,73,12,102,"[73, 74, 75]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,76,12,84,"[76, 77, 78]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',87,29,43,[87],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,104,8,122,"[104, 105, 106]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,107,8,107,[107],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,108,8,83,"[108, 109, 110]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,111,8,84,"[111, 112, 113]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,114,8,64,"[114, 115, 116]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',121,29,43,[121],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,142,8,86,"[142, 143, 144]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,145,8,105,"[145, 146, 147]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,148,8,83,"[148, 149, 150]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,151,8,115,"[151, 152, 153]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,154,8,102,"[154, 155, 156]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',162,27,41,[162],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,181,8,89,"[181, 182, 183]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,184,8,94,"[184, 185, 186]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',191,27,41,[191],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,211,8,87,"[211, 212, 213]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,214,8,94,"[214, 215, 216]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,217,8,82,"[217, 218, 219]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,220,8,98,"[220, 221, 222]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,223,8,93,"[223, 224, 225]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',230,27,41,[230],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,251,8,75,"[251, 252, 253]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,254,8,82,"[254, 255, 256]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,257,8,70,"[257, 258, 259]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,260,8,79,"[260, 261, 262]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,263,8,85,"[263, 264, 265]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,275,8,82,"[275, 276, 277]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,278,8,91,"[278, 279, 280]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,281,8,109,"[281, 282, 283]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,284,8,100,"[284, 285, 286]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,295,8,83,"[295, 296, 297]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,298,8,92,"[298, 299, 300]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,301,8,110,"[301, 302, 303]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,304,8,101,"[304, 305, 306]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,315,8,82,"[315, 316, 317]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,318,8,91,"[318, 319, 320]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,321,8,109,"[321, 322, 323]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,324,8,100,"[324, 325, 326]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,341,8,74,"[341, 342, 343]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,344,8,83,"[344, 345, 346]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,347,8,81,"[347, 348, 349]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,350,8,99,"[350, 351, 352]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,353,8,90,"[353, 354, 355]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,367,8,75,"[367, 368, 369]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,370,8,84,"[370, 371, 372]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,373,8,82,"[373, 374, 375]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,376,8,100,"[376, 377, 378]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,379,8,91,"[379, 380, 381]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,393,8,71,"[393, 394, 395]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,396,8,78,"[396, 397, 398]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,399,8,76,"[399, 400, 401]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,402,8,94,"[402, 403, 404]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,405,8,85,"[405, 406, 407]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',412,27,41,[412],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,436,8,87,"[436, 437, 438]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,439,8,94,"[439, 440, 441]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,442,8,92,"[442, 443, 444]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,445,8,114,"[445, 446, 447]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountManagerAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,448,8,101,"[448, 449, 450]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,27,8,65,"[27, 28, 29]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,30,8,48,"[30, 31, 32]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,33,8,80,[33],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,57,8,75,[57],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,58,8,61,"[58, 59, 60]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,61,8,60,"[61, 62, 63]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,64,8,77,"[64, 65, 66]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,67,8,90,"[67, 68, 69]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,99,8,74,"[99, 100, 101]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,102,8,102,"[102, 103, 104]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,105,8,100,"[105, 106, 107]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,121,8,71,"[121, 122, 123]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,124,8,94,"[124, 125, 126]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,127,8,76,"[127, 128, 129]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,152,8,85,[152],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,153,8,69,"[153, 154, 155]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,156,8,83,"[156, 157, 158]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,188,8,76,[188],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,189,8,62,"[189, 190, 191]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,192,8,84,"[192, 193, 194]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,195,8,78,"[195, 196, 197]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,198,8,82,"[198, 199, 200]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,229,8,120,"[229, 230, 231]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,232,8,145,"[232, 233, 234]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,235,8,117,"[235, 236, 237]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,250,8,69,"[250, 251, 252]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,253,8,83,"[253, 254, 255]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,256,8,77,"[256, 257, 258]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,279,8,78,[279],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,280,8,64,"[280, 281, 282]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,283,8,87,"[283, 284, 285]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,286,8,69,"[286, 287, 288]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,289,8,82,"[289, 290, 291]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,321,8,120,"[321, 322, 323]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,324,8,147,"[324, 325, 326]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,327,8,131,"[327, 328, 329]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessAccountModuleData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,339,8,67,"[339, 340, 341]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',20,27,41,[20],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,35,8,73,[35],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,36,8,57,"[36, 37, 38]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',51,27,41,[51],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,69,8,60,"[69, 70, 71]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',76,27,41,[76],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,99,8,78,"[99, 100, 101]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',106,27,41,[106],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,129,8,52,"[129, 130, 131]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',137,27,41,[137],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,159,8,84,"[159, 160, 161]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,162,8,67,"[162, 163, 164]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,165,8,80,"[165, 166, 167]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',172,27,41,[172],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,185,8,68,"[185, 186, 187]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,188,8,81,[188],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,189,8,64,"[189, 190, 191]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',196,27,41,[196],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,215,8,73,[215],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',227,27,41,[227],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,248,8,68,"[248, 249, 250]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,251,8,60,"[251, 252, 253]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',258,27,41,[258],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,282,8,72,"[282, 283, 284]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,285,8,85,[285],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,286,8,68,"[286, 287, 288]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',19,27,41,[19],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,41,8,86,[41],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',46,27,41,[46],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,76,8,67,"[76, 77, 78]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,79,8,88,"[79, 80, 81]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',94,27,41,[94],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,123,8,87,"[123, 124, 125]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,126,8,108,"[126, 127, 128]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',133,27,41,[133],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,153,8,77,"[153, 154, 155]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',160,27,41,[160],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,184,8,71,"[184, 185, 186]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',191,27,41,[191],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,222,8,74,"[222, 223, 224]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,225,8,95,"[225, 226, 227]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',232,27,41,[232],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,270,8,57,"[270, 271, 272]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',285,27,41,[285],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,307,8,60,"[307, 308, 309]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',322,27,41,[322],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,354,8,67,"[354, 355, 356]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',361,27,41,[361],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,384,8,59,"[384, 385, 386]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,387,8,70,"[387, 388, 389]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,390,8,89,"[390, 391, 392]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',397,27,41,[397],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,422,8,56,"[422, 423, 424]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',429,27,41,[429],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,459,8,72,"[459, 460, 461]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',466,27,41,[466],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,494,8,140,"[494, 495, 496]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,497,8,161,"[497, 498, 499]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',504,27,41,[504],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,540,8,58,"[540, 541, 542]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',555,27,41,[555],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,578,8,130,"[578, 579, 580]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,581,8,151,"[581, 582, 583]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,hardcoded_password_string,B105,LOW,MEDIUM,https://cwe.mitre.org/data/definitions/259.html,Possible hardcoded password: 'somePassword',596,27,41,[596],https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
tests/ru/hse/client/TestServerlessClientIntegrationData.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,628,8,62,"[628, 629, 630]",https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestStaticAnalysisRegressions.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,16,4,39,[16],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestStaticAnalysisRegressions.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,17,4,42,[17],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestStaticAnalysisRegressions.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,18,4,30,[18],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestStaticAnalysisRegressions.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,27,4,53,[27],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestStaticAnalysisRegressions.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,28,4,41,[28],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestStaticAnalysisRegressions.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,29,4,38,[29],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestStaticAnalysisRegressions.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,30,4,70,[30],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestStaticAnalysisRegressions.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,37,4,59,[37],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestStaticAnalysisRegressions.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,38,4,30,[38],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestStaticAnalysisRegressions.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,47,4,73,[47],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestStaticAnalysisRegressions.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,63,4,62,[63],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestStaticAnalysisRegressions.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,64,4,40,[64],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestStaticAnalysisRegressions.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,75,4,43,[75],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
tests/ru/hse/client/TestStaticAnalysisRegressions.py,assert_used,B101,LOW,HIGH,https://cwe.mitre.org/data/definitions/703.html,Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.,76,4,79,[76],https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
~~~~

</details>


## Итоговый прогон после исправлений

Все семь шагов завершились с кодом `0`. Flake8, проверка когнитивной сложности и Vulture вернули пустой вывод. Ниже строки из вывода остальных проверок.

```text
18 files would be left unchanged.
INFO 0 errors
No issues identified.
Files skipped (0):
85 passed in 5.51s
```
