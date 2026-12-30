

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NumberLeaseType(enum.StrEnum):
    """
    ~
    """

    PLAN = "PLAN"
    EXTRA = "EXTRA"

    def visit(self, plan: typing.Callable[[], T_Result], extra: typing.Callable[[], T_Result]) -> T_Result:
        if self is NumberLeaseType.PLAN:
            return plan()
        if self is NumberLeaseType.EXTRA:
            return extra()
