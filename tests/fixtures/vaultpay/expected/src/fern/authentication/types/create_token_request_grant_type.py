

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateTokenRequestGrantType(enum.StrEnum):
    """
    OAuth 2.0 grant type
    """

    CLIENT_CREDENTIALS = "client_credentials"
    AUTHORIZATION_CODE = "authorization_code"
    REFRESH_TOKEN = "refresh_token"

    def visit(
        self,
        client_credentials: typing.Callable[[], T_Result],
        authorization_code: typing.Callable[[], T_Result],
        refresh_token: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateTokenRequestGrantType.CLIENT_CREDENTIALS:
            return client_credentials()
        if self is CreateTokenRequestGrantType.AUTHORIZATION_CODE:
            return authorization_code()
        if self is CreateTokenRequestGrantType.REFRESH_TOKEN:
            return refresh_token()
