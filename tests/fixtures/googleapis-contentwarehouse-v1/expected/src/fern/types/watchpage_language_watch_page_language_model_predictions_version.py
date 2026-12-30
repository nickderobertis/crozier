

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WatchpageLanguageWatchPageLanguageModelPredictionsVersion(enum.StrEnum):
    """
    An identifier to recognize the model version used for this prediction.
    """

    UNKNOWN_MODEL = "UNKNOWN_MODEL"
    V2 = "V2"

    def visit(self, unknown_model: typing.Callable[[], T_Result], v2: typing.Callable[[], T_Result]) -> T_Result:
        if self is WatchpageLanguageWatchPageLanguageModelPredictionsVersion.UNKNOWN_MODEL:
            return unknown_model()
        if self is WatchpageLanguageWatchPageLanguageModelPredictionsVersion.V2:
            return v2()
