

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VerdictVerdict(enum.StrEnum):
    SAFE = "safe"
    REPLACE = "replace"
    UNINSTALL = "uninstall"

    def visit(
        self,
        safe: typing.Callable[[], T_Result],
        replace: typing.Callable[[], T_Result],
        uninstall: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VerdictVerdict.SAFE:
            return safe()
        if self is VerdictVerdict.REPLACE:
            return replace()
        if self is VerdictVerdict.UNINSTALL:
            return uninstall()
