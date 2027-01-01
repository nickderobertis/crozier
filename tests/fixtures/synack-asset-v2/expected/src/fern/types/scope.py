

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Scope(enum.StrEnum):
    """
    Set to _in_-scope means automated and manual testing _should_ occur; _out_-of-scope means automated and manual testing _must not_ occur; _discovered_ means observed through automated discovery and may be automatically removed if not observed again during subseqent discovery activities.
    """

    IN = "in"
    OUT = "out"
    DISCOVERED = "discovered"
    BLOCKED = "blocked"

    def visit(
        self,
        in_: typing.Callable[[], T_Result],
        out: typing.Callable[[], T_Result],
        discovered: typing.Callable[[], T_Result],
        blocked: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Scope.IN:
            return in_()
        if self is Scope.OUT:
            return out()
        if self is Scope.DISCOVERED:
            return discovered()
        if self is Scope.BLOCKED:
            return blocked()
