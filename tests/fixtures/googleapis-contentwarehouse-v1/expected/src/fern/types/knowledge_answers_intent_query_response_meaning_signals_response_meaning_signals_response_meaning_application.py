

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQueryResponseMeaningSignalsResponseMeaningSignalsResponseMeaningApplication(enum.StrEnum):
    """
    The intended application this response meaning is used for. It is intended for downstream dispatching.
    """

    DEFAULT = "DEFAULT"
    HEADER = "HEADER"
    VOICE_ANSWERS = "VOICE_ANSWERS"
    DISPLAY_ANSWERS = "DISPLAY_ANSWERS"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        header: typing.Callable[[], T_Result],
        voice_answers: typing.Callable[[], T_Result],
        display_answers: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is KnowledgeAnswersIntentQueryResponseMeaningSignalsResponseMeaningSignalsResponseMeaningApplication.DEFAULT
        ):
            return default()
        if (
            self
            is KnowledgeAnswersIntentQueryResponseMeaningSignalsResponseMeaningSignalsResponseMeaningApplication.HEADER
        ):
            return header()
        if (
            self
            is KnowledgeAnswersIntentQueryResponseMeaningSignalsResponseMeaningSignalsResponseMeaningApplication.VOICE_ANSWERS
        ):
            return voice_answers()
        if (
            self
            is KnowledgeAnswersIntentQueryResponseMeaningSignalsResponseMeaningSignalsResponseMeaningApplication.DISPLAY_ANSWERS
        ):
            return display_answers()
