

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .repository_webref_preprocessing_name_entity_scores import RepositoryWebrefPreprocessingNameEntityScores
from .repository_webref_preprocessing_name_variant_signals_source import (
    RepositoryWebrefPreprocessingNameVariantSignalsSource,
)


class RepositoryWebrefPreprocessingNameVariantSignals(UniversalBaseModel):
    """
    Next available tag: 33.
    """

    scores: typing.Optional[RepositoryWebrefPreprocessingNameEntityScores] = pydantic.Field(default=None)
    """
    Common prior_score/trust proto This field is shared by all sources providing this kind of data, the information has to be considered in context with the source.
    """

    source: typing.Optional[RepositoryWebrefPreprocessingNameVariantSignalsSource] = pydantic.Field(default=None)
    """
    The source of this NameVariantSignals proto
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
