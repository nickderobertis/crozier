

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_models_media_generic_music_type import NlpSemanticParsingModelsMediaGenericMusicType
from .nlp_semantic_parsing_models_media_media_annotation_list import NlpSemanticParsingModelsMediaMediaAnnotationList


class NlpSemanticParsingModelsMediaGenericMusic(UniversalBaseModel):
    """
    Example: "my library", "some music".
    """

    annotation_list: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaMediaAnnotationList],
        FieldMetadata(alias="annotationList"),
        pydantic.Field(
            alias="annotationList",
            description="Annotations from custom media annotator. Deprecated - generic music deeplinks should be added to the Provider config, not to the grammar.",
        ),
    ] = None
    """
    Annotations from custom media annotator. Deprecated - generic music deeplinks should be added to the Provider config, not to the grammar.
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

    new_music: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="newMusic"),
        pydantic.Field(alias="newMusic", description="New music."),
    ] = None
    """
    New music.
    """

    raw_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rawText"),
        pydantic.Field(alias="rawText", description='Required, corresponds to the raw text, like "my tracks"'),
    ] = None
    """
    Required, corresponds to the raw text, like "my tracks"
    """

    type: typing.Optional[NlpSemanticParsingModelsMediaGenericMusicType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_annotation_eval_data import NlpSemanticParsingAnnotationEvalData

update_forward_refs(
    NlpSemanticParsingModelsMediaGenericMusic, NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData
)
