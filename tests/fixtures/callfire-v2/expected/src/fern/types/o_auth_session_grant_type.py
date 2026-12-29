

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OAuthSessionGrantType(enum.StrEnum):
    """
    ~
    """

    AUTHORIZATION_CODE = "AUTHORIZATION_CODE"
    PASSWORD = "PASSWORD"
    REFRESH_TOKEN = "REFRESH_TOKEN"
    CLIENT_CREDENTIALS = "CLIENT_CREDENTIALS"
    JWT_BEARER = "JWT_BEARER"
    IMPERSONATE = "IMPERSONATE"
    EXCHANGE = "EXCHANGE"

    def visit(
        self,
        authorization_code: typing.Callable[[], T_Result],
        password: typing.Callable[[], T_Result],
        refresh_token: typing.Callable[[], T_Result],
        client_credentials: typing.Callable[[], T_Result],
        jwt_bearer: typing.Callable[[], T_Result],
        impersonate: typing.Callable[[], T_Result],
        exchange: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OAuthSessionGrantType.AUTHORIZATION_CODE:
            return authorization_code()
        if self is OAuthSessionGrantType.PASSWORD:
            return password()
        if self is OAuthSessionGrantType.REFRESH_TOKEN:
            return refresh_token()
        if self is OAuthSessionGrantType.CLIENT_CREDENTIALS:
            return client_credentials()
        if self is OAuthSessionGrantType.JWT_BEARER:
            return jwt_bearer()
        if self is OAuthSessionGrantType.IMPERSONATE:
            return impersonate()
        if self is OAuthSessionGrantType.EXCHANGE:
            return exchange()
