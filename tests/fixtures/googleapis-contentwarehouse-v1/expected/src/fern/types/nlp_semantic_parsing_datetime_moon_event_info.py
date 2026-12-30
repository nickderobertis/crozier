

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nlp_semantic_parsing_datetime_moon_event_info_phase import NlpSemanticParsingDatetimeMoonEventInfoPhase
from .nlp_semantic_parsing_datetime_moon_event_info_type import NlpSemanticParsingDatetimeMoonEventInfoType


class NlpSemanticParsingDatetimeMoonEventInfo(UniversalBaseModel):
    phase: typing.Optional[NlpSemanticParsingDatetimeMoonEventInfoPhase] = None
    type: typing.Optional[NlpSemanticParsingDatetimeMoonEventInfoType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
