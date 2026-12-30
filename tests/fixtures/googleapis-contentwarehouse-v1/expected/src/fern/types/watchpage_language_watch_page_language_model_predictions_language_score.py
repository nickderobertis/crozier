

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .watchpage_language_watch_page_language_model_predictions_language_score_watchpage_language import (
    WatchpageLanguageWatchPageLanguageModelPredictionsLanguageScoreWatchpageLanguage,
)


class WatchpageLanguageWatchPageLanguageModelPredictionsLanguageScore(UniversalBaseModel):
    """
    Next ID: 3
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    Score for the predicted language by the WatchPage Language model.
    """

    watchpage_language: typing_extensions.Annotated[
        typing.Optional[WatchpageLanguageWatchPageLanguageModelPredictionsLanguageScoreWatchpageLanguage],
        FieldMetadata(alias="watchpageLanguage"),
        pydantic.Field(
            alias="watchpageLanguage", description="The language predicted by the WatchPage Language model."
        ),
    ] = None
    """
    The language predicted by the WatchPage Language model.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
