

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SecretType(enum.StrEnum):
    BASIC_AUTH = "basicAuth"
    API_KEY = "apiKey"
    JWT_TOKEN = "jwtToken"
    PRIVATE_KEY = "privateKey"
    SECRET_KEY = "secretKey"
    KEY_STORE = "keyStore"
    KEY_VALUE = "keyValue"
    GENERIC = "generic"

    def visit(
        self,
        basic_auth: typing.Callable[[], T_Result],
        api_key: typing.Callable[[], T_Result],
        jwt_token: typing.Callable[[], T_Result],
        private_key: typing.Callable[[], T_Result],
        secret_key: typing.Callable[[], T_Result],
        key_store: typing.Callable[[], T_Result],
        key_value: typing.Callable[[], T_Result],
        generic: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SecretType.BASIC_AUTH:
            return basic_auth()
        if self is SecretType.API_KEY:
            return api_key()
        if self is SecretType.JWT_TOKEN:
            return jwt_token()
        if self is SecretType.PRIVATE_KEY:
            return private_key()
        if self is SecretType.SECRET_KEY:
            return secret_key()
        if self is SecretType.KEY_STORE:
            return key_store()
        if self is SecretType.KEY_VALUE:
            return key_value()
        if self is SecretType.GENERIC:
            return generic()
