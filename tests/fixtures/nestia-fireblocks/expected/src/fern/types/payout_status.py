

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PayoutStatus(enum.StrEnum):
    """
    - REQUESTED    payout requested with all its details
    - VERIFIED    payout instruction set details were verified
    - PROCESSING    payout instruction set executed and is processing
    - FINALIZED    payout done (all payout instructions completed successfully)
    - INSUFFICIENT_BALANCE    insufficient balance in the payment account (can be a temporary state)
    - FAILED    one or more of the payout instructions failed
    """

    REGISTERED = "REGISTERED"
    VERIFYING = "VERIFYING"
    IN_PROGRESS = "IN_PROGRESS"
    DONE = "DONE"
    INSUFFICIENT_BALANCE = "INSUFFICIENT_BALANCE"
    FAILED = "FAILED"

    def visit(
        self,
        registered: typing.Callable[[], T_Result],
        verifying: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        done: typing.Callable[[], T_Result],
        insufficient_balance: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PayoutStatus.REGISTERED:
            return registered()
        if self is PayoutStatus.VERIFYING:
            return verifying()
        if self is PayoutStatus.IN_PROGRESS:
            return in_progress()
        if self is PayoutStatus.DONE:
            return done()
        if self is PayoutStatus.INSUFFICIENT_BALANCE:
            return insufficient_balance()
        if self is PayoutStatus.FAILED:
            return failed()
