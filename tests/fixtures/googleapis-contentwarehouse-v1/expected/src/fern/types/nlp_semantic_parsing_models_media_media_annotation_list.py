

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .nlp_semantic_parsing_models_media_media_annotation import NlpSemanticParsingModelsMediaMediaAnnotation


class NlpSemanticParsingModelsMediaMediaAnnotationList(UniversalBaseModel):
    """
    List of MediaAnnotation. Media annotators should use the MediaAnnotationList to annotate spans instead of MediaAnnotation. This prevents exponential explosion of interpretations (consider [play $song by $artist on $device]) and allows us to have simpler tests for grammar.
    """

    annotation: typing.Optional[typing.List[NlpSemanticParsingModelsMediaMediaAnnotation]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(NlpSemanticParsingModelsMediaMediaAnnotationList)
