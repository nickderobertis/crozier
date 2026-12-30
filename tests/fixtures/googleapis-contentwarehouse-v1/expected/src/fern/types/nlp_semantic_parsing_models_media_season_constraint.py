

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class NlpSemanticParsingModelsMediaSeasonConstraint(UniversalBaseModel):
    """
    Example: "season 2" of serial
    """

    absolute_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="absoluteIndex"),
        pydantic.Field(
            alias="absoluteIndex",
            description='The absolute index of the season. 1 is the first element and -1 is the last element in the sequence, -2 is the second-to-last element, and so on. Examples: "first season" => 1 "3rd season" => 3 "last season" => -1',
        ),
    ] = None
    """
    The absolute index of the season. 1 is the first element and -1 is the last element in the sequence, -2 is the second-to-last element, and so on. Examples: "first season" => 1 "3rd season" => 3 "last season" => -1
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

    raw_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="rawText"), pydantic.Field(alias="rawText")
    ] = None
    relative_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="relativeIndex"),
        pydantic.Field(
            alias="relativeIndex",
            description='The relative index of the season. Examples: "previous season" => -1 "current season" => 0 "next season" => 1',
        ),
    ] = None
    """
    The relative index of the season. Examples: "previous season" => -1 "current season" => 0 "next season" => 1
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
    NlpSemanticParsingModelsMediaSeasonConstraint,
    NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData,
)
