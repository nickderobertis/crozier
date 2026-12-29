

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nlp_semantic_parsing_models_media_frequency import NlpSemanticParsingModelsMediaFrequency
from .nlp_semantic_parsing_models_media_lat_lng import NlpSemanticParsingModelsMediaLatLng


class NlpSemanticParsingModelsMediaRadioInfo(UniversalBaseModel):
    """
    Metadata for a radio station (both terrestrial and internet). Next ID: 4
    """

    frequency: typing.Optional[NlpSemanticParsingModelsMediaFrequency] = pydantic.Field(default=None)
    """
    Frequency of the terrestrial radio station.
    """

    location: typing.Optional[NlpSemanticParsingModelsMediaLatLng] = pydantic.Field(default=None)
    """
    Location of the radio station.
    """

    popularity: typing.Optional[float] = pydantic.Field(default=None)
    """
    Popularity of the radio station. This will be used in ranking of the radio stations. This value should be between 0 (least popular) and 5 (most popular).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
