

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .nlp_semantic_parsing_local_joiner import NlpSemanticParsingLocalJoiner


class NlpSemanticParsingLocalCompoundLocation(UniversalBaseModel):
    joiner: typing.Optional[NlpSemanticParsingLocalJoiner] = None
    location1: typing.Optional["NlpSemanticParsingLocalLocation"] = None
    location2: typing.Optional["NlpSemanticParsingLocalLocation"] = pydantic.Field(default=None)
    """
    If location_2 is absent, it should likely be interpreted as an implicit "here". For example, "nearest Starbucks" will be represented as a compound location with "Starbucks" as location_1, "nearest" as the joiner, and empty location_2.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_local_location import NlpSemanticParsingLocalLocation
from .nlp_semantic_parsing_local_vicinity_location import NlpSemanticParsingLocalVicinityLocation

update_forward_refs(
    NlpSemanticParsingLocalCompoundLocation,
    NlpSemanticParsingLocalLocation=NlpSemanticParsingLocalLocation,
    NlpSemanticParsingLocalVicinityLocation=NlpSemanticParsingLocalVicinityLocation,
)
