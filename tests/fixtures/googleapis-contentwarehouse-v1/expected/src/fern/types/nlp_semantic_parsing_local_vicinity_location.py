

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .nlp_semantic_parsing_local_extent import NlpSemanticParsingLocalExtent


class NlpSemanticParsingLocalVicinityLocation(UniversalBaseModel):
    base: typing.Optional["NlpSemanticParsingLocalLocation"] = pydantic.Field(default=None)
    """
    If the base is missing then clients should assume that it implicitly means "here". E.g., "within five miles" really means "within five miles from here"
    """

    connector: typing.Optional[str] = pydantic.Field(default=None)
    """
    The text between the extent and the base, e.g., for "50 miles from here" the connector is "from".
    """

    extent: typing.Optional[NlpSemanticParsingLocalExtent] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_local_compound_location import NlpSemanticParsingLocalCompoundLocation
from .nlp_semantic_parsing_local_location import NlpSemanticParsingLocalLocation

update_forward_refs(
    NlpSemanticParsingLocalVicinityLocation,
    NlpSemanticParsingLocalCompoundLocation=NlpSemanticParsingLocalCompoundLocation,
    NlpSemanticParsingLocalLocation=NlpSemanticParsingLocalLocation,
)
