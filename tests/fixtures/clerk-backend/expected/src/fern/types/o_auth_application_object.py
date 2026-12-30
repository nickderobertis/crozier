

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OAuthApplicationObject(enum.StrEnum):
    OAUTH_APPLICATION = "oauth_application"

    def visit(self, oauth_application: typing.Callable[[], T_Result]) -> T_Result:
        if self is OAuthApplicationObject.OAUTH_APPLICATION:
            return oauth_application()
