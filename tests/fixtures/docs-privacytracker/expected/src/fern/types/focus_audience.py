

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FocusAudience(enum.StrEnum):
    SELF = "self"
    LOVED_ONE = "loved_one"
    GUARDIAN = "guardian"

    def visit(
        self,
        self_: typing.Callable[[], T_Result],
        loved_one: typing.Callable[[], T_Result],
        guardian: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FocusAudience.SELF:
            return self_()
        if self is FocusAudience.LOVED_ONE:
            return loved_one()
        if self is FocusAudience.GUARDIAN:
            return guardian()
