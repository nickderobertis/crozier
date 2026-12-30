

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChargeStatus(enum.StrEnum):
    """
    Charge lifecycle:
    - `pending` — Created, not yet submitted to payment network
    - `processing` — Submitted, awaiting network response
    - `authorized` — Authorized (manual capture only)
    - `succeeded` — Payment completed
    - `failed` — Payment declined or errored
    - `canceled` — Canceled before settlement
    - `disputed` — Chargeback or inquiry received
    """

    PENDING = "pending"
    PROCESSING = "processing"
    AUTHORIZED = "authorized"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCELED = "canceled"
    DISPUTED = "disputed"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        processing: typing.Callable[[], T_Result],
        authorized: typing.Callable[[], T_Result],
        succeeded: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        canceled: typing.Callable[[], T_Result],
        disputed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ChargeStatus.PENDING:
            return pending()
        if self is ChargeStatus.PROCESSING:
            return processing()
        if self is ChargeStatus.AUTHORIZED:
            return authorized()
        if self is ChargeStatus.SUCCEEDED:
            return succeeded()
        if self is ChargeStatus.FAILED:
            return failed()
        if self is ChargeStatus.CANCELED:
            return canceled()
        if self is ChargeStatus.DISPUTED:
            return disputed()
