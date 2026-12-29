

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CbuaeScheduledPaymentScheduledType(enum.StrEnum):
    """
    Specifies the type of scheduled payment date provided under ScheduledPaymentDateTime.
      Encoded with allowable values of:
      "Arrival" - User1 specifies the date for the arrival of funds in the beneficiary (Creditor) account
      "Execution" - User1 specifies the date which the payment needs to be executed from the User 1 (Debtor) account.
    """

    ARRIVAL = "Arrival"
    EXECUTION = "Execution"

    def visit(self, arrival: typing.Callable[[], T_Result], execution: typing.Callable[[], T_Result]) -> T_Result:
        if self is CbuaeScheduledPaymentScheduledType.ARRIVAL:
            return arrival()
        if self is CbuaeScheduledPaymentScheduledType.EXECUTION:
            return execution()
