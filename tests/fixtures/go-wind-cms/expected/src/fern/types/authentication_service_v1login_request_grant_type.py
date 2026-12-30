

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthenticationServiceV1LoginRequestGrantType(enum.StrEnum):
    """
    授权类型，此处的值固定为"password"，必选项。
    """

    PASSWORD = "password"
    CLIENT_CREDENTIALS = "client_credentials"
    AUTHORIZATION_CODE = "authorization_code"
    REFRESH_TOKEN = "refresh_token"
    IMPLICIT = "implicit"

    def visit(
        self,
        password: typing.Callable[[], T_Result],
        client_credentials: typing.Callable[[], T_Result],
        authorization_code: typing.Callable[[], T_Result],
        refresh_token: typing.Callable[[], T_Result],
        implicit: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AuthenticationServiceV1LoginRequestGrantType.PASSWORD:
            return password()
        if self is AuthenticationServiceV1LoginRequestGrantType.CLIENT_CREDENTIALS:
            return client_credentials()
        if self is AuthenticationServiceV1LoginRequestGrantType.AUTHORIZATION_CODE:
            return authorization_code()
        if self is AuthenticationServiceV1LoginRequestGrantType.REFRESH_TOKEN:
            return refresh_token()
        if self is AuthenticationServiceV1LoginRequestGrantType.IMPLICIT:
            return implicit()
