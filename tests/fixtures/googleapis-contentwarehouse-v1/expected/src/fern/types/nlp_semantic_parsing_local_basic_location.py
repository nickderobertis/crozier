

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .nlp_semantic_parsing_local_location_element import NlpSemanticParsingLocalLocationElement


class NlpSemanticParsingLocalBasicLocation(UniversalBaseModel):
    """
    Conceptually this describes one location. Technically, this is a sequence of location elements with the intention that at least one element in the sequence is an actual location (rather than a modifier).
    """

    element: typing.Optional[typing.List[NlpSemanticParsingLocalLocationElement]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(NlpSemanticParsingLocalBasicLocation)
