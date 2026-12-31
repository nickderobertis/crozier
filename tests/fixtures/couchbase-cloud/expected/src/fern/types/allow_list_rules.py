

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AllowListRules(enum.StrEnum):
    TEMPORARY = "temporary"
    PERMANENT = "permanent"

    def visit(self, temporary: typing.Callable[[], T_Result], permanent: typing.Callable[[], T_Result]) -> T_Result:
        if self is AllowListRules.TEMPORARY:
            return temporary()
        if self is AllowListRules.PERMANENT:
            return permanent()
