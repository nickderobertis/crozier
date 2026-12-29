

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeStatementsStatementsItemNextPaymentItemType(enum.StrEnum):
    """
    Type of payment - minimum, scheduled, estimated, or other
    """

    MINIMUM = "Minimum"
    SCHEDULED = "Scheduled"
    ESTIMATED = "Estimated"
    OTHER = "Other"

    def visit(
        self,
        minimum: typing.Callable[[], T_Result],
        scheduled: typing.Callable[[], T_Result],
        estimated: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeStatementsStatementsItemNextPaymentItemType.MINIMUM:
            return minimum()
        if self is AeStatementsStatementsItemNextPaymentItemType.SCHEDULED:
            return scheduled()
        if self is AeStatementsStatementsItemNextPaymentItemType.ESTIMATED:
            return estimated()
        if self is AeStatementsStatementsItemNextPaymentItemType.OTHER:
            return other()
