

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class A2PUpgradeLeaseDtoType(enum.StrEnum):
    """
    ~
    """

    PLAN = "PLAN"
    EXTRA = "EXTRA"

    def visit(self, plan: typing.Callable[[], T_Result], extra: typing.Callable[[], T_Result]) -> T_Result:
        if self is A2PUpgradeLeaseDtoType.PLAN:
            return plan()
        if self is A2PUpgradeLeaseDtoType.EXTRA:
            return extra()
