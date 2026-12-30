

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class YoutubeDistillerModelScoreModel(enum.StrEnum):
    """
    The model trained with dist belief [going to be deprecated].
    """

    UNKNOWN = "UNKNOWN"
    HATE = "HATE"
    HARASSMENT = "HARASSMENT"
    HATE_OR_HARASSMENT = "HATE_OR_HARASSMENT"
    COMMERCIAL_INTENT = "COMMERCIAL_INTENT"
    SEVERE_HATE_HARASSMENT = "SEVERE_HATE_HARASSMENT"
    MILD_HATE_HARASSMENT = "MILD_HATE_HARASSMENT"
    MILD_HATE_HARASSMENT_V2 = "MILD_HATE_HARASSMENT_V2"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        hate: typing.Callable[[], T_Result],
        harassment: typing.Callable[[], T_Result],
        hate_or_harassment: typing.Callable[[], T_Result],
        commercial_intent: typing.Callable[[], T_Result],
        severe_hate_harassment: typing.Callable[[], T_Result],
        mild_hate_harassment: typing.Callable[[], T_Result],
        mild_hate_harassment_v2: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is YoutubeDistillerModelScoreModel.UNKNOWN:
            return unknown()
        if self is YoutubeDistillerModelScoreModel.HATE:
            return hate()
        if self is YoutubeDistillerModelScoreModel.HARASSMENT:
            return harassment()
        if self is YoutubeDistillerModelScoreModel.HATE_OR_HARASSMENT:
            return hate_or_harassment()
        if self is YoutubeDistillerModelScoreModel.COMMERCIAL_INTENT:
            return commercial_intent()
        if self is YoutubeDistillerModelScoreModel.SEVERE_HATE_HARASSMENT:
            return severe_hate_harassment()
        if self is YoutubeDistillerModelScoreModel.MILD_HATE_HARASSMENT:
            return mild_hate_harassment()
        if self is YoutubeDistillerModelScoreModel.MILD_HATE_HARASSMENT_V2:
            return mild_hate_harassment_v2()
