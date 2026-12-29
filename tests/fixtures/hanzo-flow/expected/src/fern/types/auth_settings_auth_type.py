

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthSettingsAuthType(enum.StrEnum):
    NONE = "none"
    APIKEY = "apikey"
    OAUTH = "oauth"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        apikey: typing.Callable[[], T_Result],
        oauth: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AuthSettingsAuthType.NONE:
            return none()
        if self is AuthSettingsAuthType.APIKEY:
            return apikey()
        if self is AuthSettingsAuthType.OAUTH:
            return oauth()
