

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class NlpSemanticParsingModelsShoppingAssistantStore(UniversalBaseModel):
    """
    A merchant's physical store.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Local store identifier.
    """

    location: typing.Optional["NlpSemanticParsingLocalLocation"] = pydantic.Field(default=None)
    """
    The location of the store.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    A name for the store. Example: Walmart - Cranberry
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_local_compound_location import NlpSemanticParsingLocalCompoundLocation
from .nlp_semantic_parsing_local_location import NlpSemanticParsingLocalLocation
from .nlp_semantic_parsing_local_vicinity_location import NlpSemanticParsingLocalVicinityLocation

update_forward_refs(
    NlpSemanticParsingModelsShoppingAssistantStore,
    NlpSemanticParsingLocalCompoundLocation=NlpSemanticParsingLocalCompoundLocation,
    NlpSemanticParsingLocalLocation=NlpSemanticParsingLocalLocation,
    NlpSemanticParsingLocalVicinityLocation=NlpSemanticParsingLocalVicinityLocation,
)
