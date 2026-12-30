

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .watchpage_language_watch_page_language_model_predictions_language_score import (
    WatchpageLanguageWatchPageLanguageModelPredictionsLanguageScore,
)
from .watchpage_language_watch_page_language_model_predictions_version import (
    WatchpageLanguageWatchPageLanguageModelPredictionsVersion,
)


class WatchpageLanguageWatchPageLanguageModelPredictions(UniversalBaseModel):
    """
    Next ID: 4
    """

    language_score: typing_extensions.Annotated[
        typing.Optional[typing.List[WatchpageLanguageWatchPageLanguageModelPredictionsLanguageScore]],
        FieldMetadata(alias="languageScore"),
        pydantic.Field(
            alias="languageScore",
            description="A list of watchpage languages predicted arranged according to their scores.",
        ),
    ] = None
    """
    A list of watchpage languages predicted arranged according to their scores.
    """

    uses_speech_signals: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="usesSpeechSignals"),
        pydantic.Field(
            alias="usesSpeechSignals", description="Does the prediction uses speech signals like audio language."
        ),
    ] = None
    """
    Does the prediction uses speech signals like audio language.
    """

    version: typing.Optional[WatchpageLanguageWatchPageLanguageModelPredictionsVersion] = pydantic.Field(default=None)
    """
    An identifier to recognize the model version used for this prediction.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
