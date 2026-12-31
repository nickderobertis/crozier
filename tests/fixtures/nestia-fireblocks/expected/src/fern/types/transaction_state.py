

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TransactionState(enum.StrEnum):
    SUBMITTED = "SUBMITTED"
    QUEUED = "QUEUED"
    PENDING_AUTHORIZATION = "PENDING_AUTHORIZATION"
    PENDING_SIGNATURE = "PENDING_SIGNATURE"
    BROADCASTING = "BROADCASTING"
    PENDING3RD_PARTY_MANUAL_APPROVAL = "PENDING_3RD_PARTY_MANUAL_APPROVAL"
    PENDING3RD_PARTY = "PENDING_3RD_PARTY"
    PENDING = "PENDING"
    CONFIRMING = "CONFIRMING"
    CONFIRMED = "CONFIRMED"
    COMPLETED = "COMPLETED"
    PARTIALLY_COMPLETED = "PARTIALLY_COMPLETED"
    PENDING_AML_SCREENING = "PENDING_AML_SCREENING"
    CANCELLING = "CANCELLING"
    CANCELLED = "CANCELLED"
    REJECTED = "REJECTED"
    BLOCKED = "BLOCKED"
    FAILED = "FAILED"
    TIMEOUT = "TIMEOUT"

    def visit(
        self,
        submitted: typing.Callable[[], T_Result],
        queued: typing.Callable[[], T_Result],
        pending_authorization: typing.Callable[[], T_Result],
        pending_signature: typing.Callable[[], T_Result],
        broadcasting: typing.Callable[[], T_Result],
        pending3rd_party_manual_approval: typing.Callable[[], T_Result],
        pending3rd_party: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        confirming: typing.Callable[[], T_Result],
        confirmed: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        partially_completed: typing.Callable[[], T_Result],
        pending_aml_screening: typing.Callable[[], T_Result],
        cancelling: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
        blocked: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        timeout: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TransactionState.SUBMITTED:
            return submitted()
        if self is TransactionState.QUEUED:
            return queued()
        if self is TransactionState.PENDING_AUTHORIZATION:
            return pending_authorization()
        if self is TransactionState.PENDING_SIGNATURE:
            return pending_signature()
        if self is TransactionState.BROADCASTING:
            return broadcasting()
        if self is TransactionState.PENDING3RD_PARTY_MANUAL_APPROVAL:
            return pending3rd_party_manual_approval()
        if self is TransactionState.PENDING3RD_PARTY:
            return pending3rd_party()
        if self is TransactionState.PENDING:
            return pending()
        if self is TransactionState.CONFIRMING:
            return confirming()
        if self is TransactionState.CONFIRMED:
            return confirmed()
        if self is TransactionState.COMPLETED:
            return completed()
        if self is TransactionState.PARTIALLY_COMPLETED:
            return partially_completed()
        if self is TransactionState.PENDING_AML_SCREENING:
            return pending_aml_screening()
        if self is TransactionState.CANCELLING:
            return cancelling()
        if self is TransactionState.CANCELLED:
            return cancelled()
        if self is TransactionState.REJECTED:
            return rejected()
        if self is TransactionState.BLOCKED:
            return blocked()
        if self is TransactionState.FAILED:
            return failed()
        if self is TransactionState.TIMEOUT:
            return timeout()
