

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PayoutState(enum.StrEnum):
    """
    - CREATED - payout instruction set created with all its details
    - FILE_FOUND - new file found in the FTP
    - REQUESTED - payout requested with all its details
    - TRANSLATED - payout instruction account IDs identified and translated
    - PROCESSING - payout instruction set executed and is processing
    - SUBMITTED - transactions submitted for payout instructions
    - FINALIZED - payout finished processing, all transactions processed successfully
    - INSUFFICIENT_BALANCE - insufficient balance in the payment account (can be a temporary state)
    - FAILED - one or more of the payout instructions failed
    """

    CREATED = "CREATED"
    FILE_FOUND = "FILE_FOUND"
    REQUESTED = "REQUESTED"
    TRANSLATED = "TRANSLATED"
    PROCESSING = "PROCESSING"
    SUBMITTED = "SUBMITTED"
    FINALIZED = "FINALIZED"
    INSUFFICIENT_BALANCE = "INSUFFICIENT_BALANCE"
    FAILED = "FAILED"

    def visit(
        self,
        created: typing.Callable[[], T_Result],
        file_found: typing.Callable[[], T_Result],
        requested: typing.Callable[[], T_Result],
        translated: typing.Callable[[], T_Result],
        processing: typing.Callable[[], T_Result],
        submitted: typing.Callable[[], T_Result],
        finalized: typing.Callable[[], T_Result],
        insufficient_balance: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PayoutState.CREATED:
            return created()
        if self is PayoutState.FILE_FOUND:
            return file_found()
        if self is PayoutState.REQUESTED:
            return requested()
        if self is PayoutState.TRANSLATED:
            return translated()
        if self is PayoutState.PROCESSING:
            return processing()
        if self is PayoutState.SUBMITTED:
            return submitted()
        if self is PayoutState.FINALIZED:
            return finalized()
        if self is PayoutState.INSUFFICIENT_BALANCE:
            return insufficient_balance()
        if self is PayoutState.FAILED:
            return failed()
