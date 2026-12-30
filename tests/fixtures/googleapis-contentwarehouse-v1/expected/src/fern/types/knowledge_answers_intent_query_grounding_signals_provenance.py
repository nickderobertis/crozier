

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQueryGroundingSignalsProvenance(enum.StrEnum):
    UNKNOWN_PROVENANCE = "UNKNOWN_PROVENANCE"
    FIELD_CANDIDATE = "FIELD_CANDIDATE"

    def visit(
        self, unknown_provenance: typing.Callable[[], T_Result], field_candidate: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is KnowledgeAnswersIntentQueryGroundingSignalsProvenance.UNKNOWN_PROVENANCE:
            return unknown_provenance()
        if self is KnowledgeAnswersIntentQueryGroundingSignalsProvenance.FIELD_CANDIDATE:
            return field_candidate()
