

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OAuthTokenEndpointAuthMethod(enum.StrEnum):
    """
    OAuth token endpoint auth method
    """

    CLIENT_SECRET_POST = "client_secret_post"
    CLIENT_SECRET_BASIC = "client_secret_basic"

    def visit(
        self, client_secret_post: typing.Callable[[], T_Result], client_secret_basic: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is OAuthTokenEndpointAuthMethod.CLIENT_SECRET_POST:
            return client_secret_post()
        if self is OAuthTokenEndpointAuthMethod.CLIENT_SECRET_BASIC:
            return client_secret_basic()
