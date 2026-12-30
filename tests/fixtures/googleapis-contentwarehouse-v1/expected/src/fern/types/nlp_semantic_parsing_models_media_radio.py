

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_models_media_frequency import NlpSemanticParsingModelsMediaFrequency
from .nlp_semantic_parsing_models_media_media_annotation_list import NlpSemanticParsingModelsMediaMediaAnnotationList


class NlpSemanticParsingModelsMediaRadio(UniversalBaseModel):
    """
    Example: "107.7 the bone"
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
    If true, indicates the user wants their favorite radio station to be played. Ex: [play my favorites on radio]
    """

    frequency: typing.Optional[NlpSemanticParsingModelsMediaFrequency] = pydantic.Field(default=None)
    """
    This proto may only be partially filled depending on the query. ## Some examples (all of them have open_intent): ## | Query |radio.raw_text|radio.frequency.band|radio.frequency.value| |[play kqed fm]| [kqed fm] | [fm] | N/A | |[play 88.5 fm]| [88.5 fm] | [fm] | 88.5 | | [play 88.5 | [88.5] | N/A | 88.5 | ## | [play fm] | [fm] | [fm] | N/A |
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

    is_from_fast_path: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isFromFastPath"),
        pydantic.Field(alias="isFromFastPath", description="Is annotated by Nimble for the media Fast Path."),
    ] = None
    """
    Is annotated by Nimble for the media Fast Path.
    """

    qref: typing.Optional["NlpSemanticParsingQRefAnnotation"] = None
    raw_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rawText"),
        pydantic.Field(alias="rawText", description='Required, corresponds to the raw text, like "107.7"'),
    ] = None
    """
    Required, corresponds to the raw text, like "107.7"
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
    NlpSemanticParsingModelsMediaRadio,
    NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData,
    NlpSemanticParsingQRefAnnotation=NlpSemanticParsingQRefAnnotation,
)
