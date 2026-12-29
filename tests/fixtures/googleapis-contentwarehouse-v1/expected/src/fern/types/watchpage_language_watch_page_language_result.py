

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .watchpage_language_watch_page_language_model_predictions import WatchpageLanguageWatchPageLanguageModelPredictions
from .watchpage_language_watch_page_language_result_watchpage_language import (
    WatchpageLanguageWatchPageLanguageResultWatchpageLanguage,
)


class WatchpageLanguageWatchPageLanguageResult(UniversalBaseModel):
    """
    Next ID: 3
    """

    predictions: typing.Optional[typing.List[WatchpageLanguageWatchPageLanguageModelPredictions]] = pydantic.Field(
        default=None
    )
    """
    Versioned WatchPageLanguageResults. This is to experiment and launch new models. The first prediction is the latest production version.
    """

    watchpage_language: typing_extensions.Annotated[
        typing.Optional[WatchpageLanguageWatchPageLanguageResultWatchpageLanguage],
        FieldMetadata(alias="watchpageLanguage"),
        pydantic.Field(
            alias="watchpageLanguage",
            description="The language predicted by the V1 WatchPage Language model. For new and experimental versions use versioned_language_result.",
        ),
    ] = None
    """
    The language predicted by the V1 WatchPage Language model. For new and experimental versions use versioned_language_result.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
