

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthType(enum.StrEnum):
    """
    Type of auth scheme. This enum is not supported in Gemini API.
    """

    AUTH_TYPE_UNSPECIFIED = "AUTH_TYPE_UNSPECIFIED"
    NO_AUTH = "NO_AUTH"
    API_KEY_AUTH = "API_KEY_AUTH"
    HTTP_BASIC_AUTH = "HTTP_BASIC_AUTH"
    GOOGLE_SERVICE_ACCOUNT_AUTH = "GOOGLE_SERVICE_ACCOUNT_AUTH"
    OAUTH = "OAUTH"
    OIDC_AUTH = "OIDC_AUTH"

    def visit(
        self,
        auth_type_unspecified: typing.Callable[[], T_Result],
        no_auth: typing.Callable[[], T_Result],
        api_key_auth: typing.Callable[[], T_Result],
        http_basic_auth: typing.Callable[[], T_Result],
        google_service_account_auth: typing.Callable[[], T_Result],
        oauth: typing.Callable[[], T_Result],
        oidc_auth: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AuthType.AUTH_TYPE_UNSPECIFIED:
            return auth_type_unspecified()
        if self is AuthType.NO_AUTH:
            return no_auth()
        if self is AuthType.API_KEY_AUTH:
            return api_key_auth()
        if self is AuthType.HTTP_BASIC_AUTH:
            return http_basic_auth()
        if self is AuthType.GOOGLE_SERVICE_ACCOUNT_AUTH:
            return google_service_account_auth()
        if self is AuthType.OAUTH:
            return oauth()
        if self is AuthType.OIDC_AUTH:
            return oidc_auth()
