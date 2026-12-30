

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepairStatus(enum.StrEnum):
    """
    Repair and readiness classification distinct from lifecycle.

    Types BOTH durable columns that carry this classification:
    ``threads.repair_status`` and ``threads.execution_readiness``. The two ask
    different questions — what is wrong with this run, and is it fit to resume —
    but they answer from this one closed set, so a new member becomes available
    to both at once and neither can drift into a private vocabulary.
    """

    HEALTHY = "healthy"
    PAUSED_RESUMABLE = "paused_resumable"
    CANCEL_PENDING = "cancel_pending"
    REPLAY_GAP = "replay_gap"
    CHECKPOINT_UNAVAILABLE = "checkpoint_unavailable"
    NEEDS_RECONCILIATION = "needs_reconciliation"
    OPERATOR_INTERVENTION_REQUIRED = "operator_intervention_required"

    def visit(
        self,
        healthy: typing.Callable[[], T_Result],
        paused_resumable: typing.Callable[[], T_Result],
        cancel_pending: typing.Callable[[], T_Result],
        replay_gap: typing.Callable[[], T_Result],
        checkpoint_unavailable: typing.Callable[[], T_Result],
        needs_reconciliation: typing.Callable[[], T_Result],
        operator_intervention_required: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepairStatus.HEALTHY:
            return healthy()
        if self is RepairStatus.PAUSED_RESUMABLE:
            return paused_resumable()
        if self is RepairStatus.CANCEL_PENDING:
            return cancel_pending()
        if self is RepairStatus.REPLAY_GAP:
            return replay_gap()
        if self is RepairStatus.CHECKPOINT_UNAVAILABLE:
            return checkpoint_unavailable()
        if self is RepairStatus.NEEDS_RECONCILIATION:
            return needs_reconciliation()
        if self is RepairStatus.OPERATOR_INTERVENTION_REQUIRED:
            return operator_intervention_required()
