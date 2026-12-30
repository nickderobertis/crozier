

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nlp_semantic_parsing_models_media_frequency_band import NlpSemanticParsingModelsMediaFrequencyBand


class NlpSemanticParsingModelsMediaFrequency(UniversalBaseModel):
    """
    Defines a frequency for a terrestrial radio station. For instance, 99.1 FM, 730 AM, etc. Next ID: 4
    """

    band: typing.Optional[NlpSemanticParsingModelsMediaFrequencyBand] = pydantic.Field(default=None)
    """
    The broadcast band used by the radio station.
    """

    value: typing.Optional[float] = pydantic.Field(default=None)
    """
    Frequency in MHz (for FM) and KHz (for AM).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
