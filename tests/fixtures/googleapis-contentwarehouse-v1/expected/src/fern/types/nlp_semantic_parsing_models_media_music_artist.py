

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_models_media_media_annotation_list import NlpSemanticParsingModelsMediaMediaAnnotationList


class NlpSemanticParsingModelsMediaMusicArtist(UniversalBaseModel):
    """
    Example: "The Beatles"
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

    favorite: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true, indicates the user wants their favorite album. Like [play my favorite album my Eminem]
    """

    is_from_fast_path: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isFromFastPath"),
        pydantic.Field(alias="isFromFastPath", description="Is annotated by Nimble for the media Fast Path."),
    ] = None
    """
    Is annotated by Nimble for the media Fast Path.
    """

    play_more: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="playMore"),
        pydantic.Field(alias="playMore", description="More from this artist."),
    ] = None
    """
    More from this artist.
    """

    qref: typing.Optional["NlpSemanticParsingQRefAnnotation"] = None
    raw_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rawText"),
        pydantic.Field(alias="rawText", description='Required, corresponds to the raw text, like "The Beatles"'),
    ] = None
    """
    Required, corresponds to the raw text, like "The Beatles"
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
    NlpSemanticParsingModelsMediaMusicArtist,
    NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData,
    NlpSemanticParsingQRefAnnotation=NlpSemanticParsingQRefAnnotation,
)
