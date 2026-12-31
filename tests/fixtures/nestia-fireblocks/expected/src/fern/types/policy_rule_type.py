

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PolicyRuleType(enum.StrEnum):
    """
    Policy rule type
    """

    TRANSFER = "TRANSFER"

    def visit(self, transfer: typing.Callable[[], T_Result]) -> T_Result:
        if self is PolicyRuleType.TRANSFER:
            return transfer()
