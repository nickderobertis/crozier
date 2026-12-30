

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class NlpSemanticParsingModelsDialogReferentsListSelection(UniversalBaseModel):
    """
    Represents the user's selection from a list of alternatives.
    """

    eval_data: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingAnnotationEvalData"],
        FieldMetadata(alias="evalData"),
        pydantic.Field(alias="evalData"),
    ] = None
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    A unique identifier that is the canonical value for the chosen list item. If we are selecting among fields, this is the field_id specified in the corresponding DialogField.
    """

    loose_offset_restriction: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="looseOffsetRestriction"),
        pydantic.Field(
            alias="looseOffsetRestriction",
            description='If true, semantic function should look at watch actions in the following display entity if the first one is not playable. This is useful for "Play it" on entity page.',
        ),
    ] = None
    """
    If true, semantic function should look at watch actions in the following display entity if the first one is not playable. This is useful for "Play it" on entity page.
    """

    offset: typing.Optional[int] = pydantic.Field(default=None)
    """
    The offset within the list, if know. If the list of values wasn't known (e.g. from the discourse context) then the offset is a zero-based mapping of the ordinal value of the selection ("first one" maps to zero; "last one" to minus one).
    """

    raw_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rawText"),
        pydantic.Field(
            alias="rawText",
            description="When the user selects a list value by name then this is the matched text from the utterance. Note that, if the list of values is known, then the aqua annotator should have mapped it to an offset.",
        ),
    ] = None
    """
    When the user selects a list value by name then this is the matched text from the utterance. Note that, if the list of values is known, then the aqua annotator should have mapped it to an offset.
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
    NlpSemanticParsingModelsDialogReferentsListSelection,
    NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData,
)
