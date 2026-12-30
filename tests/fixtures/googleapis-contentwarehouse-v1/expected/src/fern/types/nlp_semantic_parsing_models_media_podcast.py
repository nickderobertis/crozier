

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class NlpSemanticParsingModelsMediaPodcast(UniversalBaseModel):
    """
    Example: "This American Life"
    """

    eval_data: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingAnnotationEvalData"],
        FieldMetadata(alias="evalData"),
        pydantic.Field(
            alias="evalData",
            description="Required, but should only be used inside Aqua and must not be used by outside clients!!",
        ),
    ] = None
    """
    Required, but should only be used inside Aqua and must not be used by outside clients!!
    """

    is_annotated_from_text: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isAnnotatedFromText"),
        pydantic.Field(
            alias="isAnnotatedFromText",
            description="Annotation comes from a text annotator. Needed to boost recall. Typically need to be verified in superroot, and have separate scoring.",
        ),
    ] = None
    """
    Annotation comes from a text annotator. Needed to boost recall. Typically need to be verified in superroot, and have separate scoring.
    """

    normalized_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="normalizedText"),
        pydantic.Field(alias="normalizedText", description="Optional, some canonical name for the playlist."),
    ] = None
    """
    Optional, some canonical name for the playlist.
    """

    qref: typing.Optional["NlpSemanticParsingQRefAnnotation"] = None
    raw_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rawText"),
        pydantic.Field(alias="rawText", description='Required, corresponds to the raw text, like "this american life"'),
    ] = None
    """
    Required, corresponds to the raw text, like "this american life"
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_annotation_eval_data import NlpSemanticParsingAnnotationEvalData
from .nlp_semantic_parsing_q_ref_annotation import NlpSemanticParsingQRefAnnotation

update_forward_refs(
    NlpSemanticParsingModelsMediaPodcast,
    NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData,
    NlpSemanticParsingQRefAnnotation=NlpSemanticParsingQRefAnnotation,
)
