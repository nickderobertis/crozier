

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_models_media_media_annotation_list import NlpSemanticParsingModelsMediaMediaAnnotationList
from .nlp_semantic_parsing_models_media_music_playlist_special import NlpSemanticParsingModelsMediaMusicPlaylistSpecial


class NlpSemanticParsingModelsMediaMusicPlaylist(UniversalBaseModel):
    """
    Example: "gym playlist"
    """

    annotation_list: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingModelsMediaMediaAnnotationList],
        FieldMetadata(alias="annotationList"),
        pydantic.Field(alias="annotationList", description="Annotations from custom media annotator."),
    ] = None
    """
    Annotations from custom media annotator.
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

    longtail_mood: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="longtailMood"),
        pydantic.Field(
            alias="longtailMood",
            description="If the model is confident that this is a bizarre long-tail mood-based playlist, it can send a signal to downstream systems (that might do things like generate random music) Example: * [play music for brushing my teeth with the lights off on tuesday] This is pretty much an 'easter egg' -- it is not critical.",
        ),
    ] = None
    """
    If the model is confident that this is a bizarre long-tail mood-based playlist, it can send a signal to downstream systems (that might do things like generate random music) Example: * [play music for brushing my teeth with the lights off on tuesday] This is pretty much an 'easter egg' -- it is not critical.
    """

    normalized_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="normalizedText"),
        pydantic.Field(alias="normalizedText", description="Optional, some canonical name for the playlist."),
    ] = None
    """
    Optional, some canonical name for the playlist.
    """

    qref: typing.Optional["NlpSemanticParsingQRefAnnotation"] = pydantic.Field(default=None)
    """
    Needed for proto conformance in Semantic Parsing.
    """

    raw_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rawText"),
        pydantic.Field(
            alias="rawText", description='Required, corresponds to the raw text, like "80s remix" (tokenized)'
        ),
    ] = None
    """
    Required, corresponds to the raw text, like "80s remix" (tokenized)
    """

    special: typing.Optional[NlpSemanticParsingModelsMediaMusicPlaylistSpecial] = None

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
    NlpSemanticParsingModelsMediaMusicPlaylist,
    NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData,
    NlpSemanticParsingQRefAnnotation=NlpSemanticParsingQRefAnnotation,
)
