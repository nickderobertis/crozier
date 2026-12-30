

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeDateTimeGroundingStage(enum.StrEnum):
    UNKNOWN_GROUNDING_STAGE = "UNKNOWN_GROUNDING_STAGE"
    UNGROUNDED = "UNGROUNDED"
    UNGROUNDED_COMPOSITION = "UNGROUNDED_COMPOSITION"
    RESOLVED = "RESOLVED"
    PARTIALLY_GROUNDED = "PARTIALLY_GROUNDED"
    FULLY_GROUNDED = "FULLY_GROUNDED"

    def visit(
        self,
        unknown_grounding_stage: typing.Callable[[], T_Result],
        ungrounded: typing.Callable[[], T_Result],
        ungrounded_composition: typing.Callable[[], T_Result],
        resolved: typing.Callable[[], T_Result],
        partially_grounded: typing.Callable[[], T_Result],
        fully_grounded: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeDateTimeGroundingStage.UNKNOWN_GROUNDING_STAGE:
            return unknown_grounding_stage()
        if self is NlpSemanticParsingDatetimeDateTimeGroundingStage.UNGROUNDED:
            return ungrounded()
        if self is NlpSemanticParsingDatetimeDateTimeGroundingStage.UNGROUNDED_COMPOSITION:
            return ungrounded_composition()
        if self is NlpSemanticParsingDatetimeDateTimeGroundingStage.RESOLVED:
            return resolved()
        if self is NlpSemanticParsingDatetimeDateTimeGroundingStage.PARTIALLY_GROUNDED:
            return partially_grounded()
        if self is NlpSemanticParsingDatetimeDateTimeGroundingStage.FULLY_GROUNDED:
            return fully_grounded()
