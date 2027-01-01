

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PreviewRuleMatchesRequestType(enum.StrEnum):
    USER = "user"
    IPPORT = "ipport"

    def visit(self, user: typing.Callable[[], T_Result], ipport: typing.Callable[[], T_Result]) -> T_Result:
        if self is PreviewRuleMatchesRequestType.USER:
            return user()
        if self is PreviewRuleMatchesRequestType.IPPORT:
            return ipport()
