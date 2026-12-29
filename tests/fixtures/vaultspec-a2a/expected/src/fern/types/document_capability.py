

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DocumentCapability(enum.StrEnum):
    """
    One concrete vault document a preset's topology can produce.

    Distinct from :class:`AuthoringCapability`, which says only WHETHER a preset
    authors documents; this says WHICH. The two are served side by side and a
    reader needs both, so they are not collapsible: a preset can be
    document-authoring while producing a set this vocabulary does not yet name.

    Members follow the research_adr phase machine's three gated outputs. The
    vocabulary is deliberately narrower than the set of documents the wider
    system knows about - an audit or a reference record has no producing
    topology here, and a member with no producer would advertise a deliverable
    no preset can deliver.
    """

    RESEARCH_DOCUMENT = "research_document"
    ARCHITECTURE_DECISION = "architecture_decision"
    PLAN_DOCUMENT = "plan_document"

    def visit(
        self,
        research_document: typing.Callable[[], T_Result],
        architecture_decision: typing.Callable[[], T_Result],
        plan_document: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DocumentCapability.RESEARCH_DOCUMENT:
            return research_document()
        if self is DocumentCapability.ARCHITECTURE_DECISION:
            return architecture_decision()
        if self is DocumentCapability.PLAN_DOCUMENT:
            return plan_document()
