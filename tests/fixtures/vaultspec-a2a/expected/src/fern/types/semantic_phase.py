

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SemanticPhase(enum.StrEnum):
    """
    What a run is product-visibly doing, in terms that name no graph node.

    The one vocabulary for a run's semantic position, served on run-status as
    ``semantic_phase``, on the run-start and commit acknowledgements as
    ``semantic_status``, and stamped onto progress frames. Those three fields
    ask the same question at different moments, so they answer from this set.

    It is deliberately wider than the authoring phases alone. A run outside the
    research_adr topology, or between nodes, is honestly ``RUNNING`` rather than
    given a fabricated authoring phase, and a run that has not dispatched is
    ``STARTING``. The terminal members collapse the lifecycle pairs a product
    reader cannot act on separately: an archived run reads ``COMPLETED`` and a
    cancelling one reads ``CANCELLED``, because the distinction is a lifecycle
    fact and this vocabulary is a product one.

    ``RECOVERY_REQUIRED`` is the only member that is not a position: it says the
    run cannot advance until it is repaired, which is what a reader needs before
    any phase detail matters.
    """

    STARTING = "starting"
    RUNNING = "running"
    RESEARCHING = "researching"
    SYNTHESIZING_RESEARCH = "synthesizing_research"
    REVIEWING_RESEARCH = "reviewing_research"
    AWAITING_RESEARCH_DECISION = "awaiting_research_decision"
    WRITING_ADR = "writing_adr"
    REVIEWING_ADR = "reviewing_adr"
    AWAITING_ADR_DECISION = "awaiting_adr_decision"
    WRITING_PLAN = "writing_plan"
    REVIEWING_PLAN = "reviewing_plan"
    AWAITING_PLAN_DECISION = "awaiting_plan_decision"
    RECOVERY_REQUIRED = "recovery_required"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"

    def visit(
        self,
        starting: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        researching: typing.Callable[[], T_Result],
        synthesizing_research: typing.Callable[[], T_Result],
        reviewing_research: typing.Callable[[], T_Result],
        awaiting_research_decision: typing.Callable[[], T_Result],
        writing_adr: typing.Callable[[], T_Result],
        reviewing_adr: typing.Callable[[], T_Result],
        awaiting_adr_decision: typing.Callable[[], T_Result],
        writing_plan: typing.Callable[[], T_Result],
        reviewing_plan: typing.Callable[[], T_Result],
        awaiting_plan_decision: typing.Callable[[], T_Result],
        recovery_required: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SemanticPhase.STARTING:
            return starting()
        if self is SemanticPhase.RUNNING:
            return running()
        if self is SemanticPhase.RESEARCHING:
            return researching()
        if self is SemanticPhase.SYNTHESIZING_RESEARCH:
            return synthesizing_research()
        if self is SemanticPhase.REVIEWING_RESEARCH:
            return reviewing_research()
        if self is SemanticPhase.AWAITING_RESEARCH_DECISION:
            return awaiting_research_decision()
        if self is SemanticPhase.WRITING_ADR:
            return writing_adr()
        if self is SemanticPhase.REVIEWING_ADR:
            return reviewing_adr()
        if self is SemanticPhase.AWAITING_ADR_DECISION:
            return awaiting_adr_decision()
        if self is SemanticPhase.WRITING_PLAN:
            return writing_plan()
        if self is SemanticPhase.REVIEWING_PLAN:
            return reviewing_plan()
        if self is SemanticPhase.AWAITING_PLAN_DECISION:
            return awaiting_plan_decision()
        if self is SemanticPhase.RECOVERY_REQUIRED:
            return recovery_required()
        if self is SemanticPhase.COMPLETED:
            return completed()
        if self is SemanticPhase.FAILED:
            return failed()
        if self is SemanticPhase.CANCELLED:
            return cancelled()
