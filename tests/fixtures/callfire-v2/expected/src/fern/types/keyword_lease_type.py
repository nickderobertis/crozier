

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KeywordLeaseType(enum.StrEnum):
    """
    ~
    """

    PLAN = "PLAN"
    EXTRA = "EXTRA"

    def visit(self, plan: typing.Callable[[], T_Result], extra: typing.Callable[[], T_Result]) -> T_Result:
        if self is KeywordLeaseType.PLAN:
            return plan()
        if self is KeywordLeaseType.EXTRA:
            return extra()
