

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class NlpSemanticParsingModelsCommunicationPhoneType(UniversalBaseModel):
    """
    The type of contact (mobile, home, work, etc). NOTE: Unfortunately the name of this message is a misnomer. Contact type would be a better name.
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
        pydantic.Field(alias="isAnnotatedFromText", description="Whether the annotation is from $Text."),
    ] = None
    """
    Whether the annotation is from $Text.
    """

    normalized_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="normalizedText"),
        pydantic.Field(alias="normalizedText", description='Normalized (canonicalized) text, e.g. "mobile".'),
    ] = None
    """
    Normalized (canonicalized) text, e.g. "mobile".
    """

    original_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="originalText"),
        pydantic.Field(alias="originalText", description='Original text in query, e.g. "cell".'),
    ] = None
    """
    Original text in query, e.g. "cell".
    """

    raw_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rawText"),
        pydantic.Field(alias="rawText", description="DEPRECATED. Used original_text instead."),
    ] = None
    """
    DEPRECATED. Used original_text instead.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_annotation_eval_data import NlpSemanticParsingAnnotationEvalData

update_forward_refs(
    NlpSemanticParsingModelsCommunicationPhoneType,
    NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData,
)
