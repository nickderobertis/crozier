

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PayoutInstructionState(enum.StrEnum):
    """
    - NOT_STARTED    - waiting to start
    - TRANSACTION_SENT - an underlying transaction was sent
    - COMPLETED    - completed successfully
    - FAILED - failed
    - TRANSLATION_ERROR -lookup of the destination failed (due to changes in the underlying whitelisted external wallet or similar)
    - SKIPPED- no transaction(s) created for this instruction
    """

    NOT_STARTED = "NOT_STARTED"
    TRANSACTION_SENT = "TRANSACTION_SENT"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    TRANSLATION_ERROR = "TRANSLATION_ERROR"
    SKIPPED = "SKIPPED"

    def visit(
        self,
        not_started: typing.Callable[[], T_Result],
        transaction_sent: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        translation_error: typing.Callable[[], T_Result],
        skipped: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PayoutInstructionState.NOT_STARTED:
            return not_started()
        if self is PayoutInstructionState.TRANSACTION_SENT:
            return transaction_sent()
        if self is PayoutInstructionState.COMPLETED:
            return completed()
        if self is PayoutInstructionState.FAILED:
            return failed()
        if self is PayoutInstructionState.TRANSLATION_ERROR:
            return translation_error()
        if self is PayoutInstructionState.SKIPPED:
            return skipped()
