

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AchBankAccountSummaryAccountType(enum.StrEnum):
    CHECKING = "checking"
    SAVINGS = "savings"

    def visit(self, checking: typing.Callable[[], T_Result], savings: typing.Callable[[], T_Result]) -> T_Result:
        if self is AchBankAccountSummaryAccountType.CHECKING:
            return checking()
        if self is AchBankAccountSummaryAccountType.SAVINGS:
            return savings()
