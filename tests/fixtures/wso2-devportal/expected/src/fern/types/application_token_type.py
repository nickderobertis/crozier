

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ApplicationTokenType(enum.StrEnum):
    """
    Type of the access token generated for this application.

    **OAUTH:** A UUID based access token
    **JWT:** A self-contained, signed JWT based access token which is issued by default.
    """

    OAUTH = "OAUTH"
    JWT = "JWT"

    def visit(self, oauth: typing.Callable[[], T_Result], jwt: typing.Callable[[], T_Result]) -> T_Result:
        if self is ApplicationTokenType.OAUTH:
            return oauth()
        if self is ApplicationTokenType.JWT:
            return jwt()
