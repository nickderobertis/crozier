

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_models_dialog_referents_list_selection import (
    NlpSemanticParsingModelsDialogReferentsListSelection,
)


class NlpSemanticParsingModelsDialogReferentsDialogReferents(UniversalBaseModel):
    """
    Will be used by dialog_referent subgrammar to emit types annotations from DialogReferentsAnnotator and $DialogReferentOrdinal rules.
    """

    eval_data: typing_extensions.Annotated[
        typing.Optional["NlpSemanticParsingAnnotationEvalData"],
        FieldMetadata(alias="evalData"),
        pydantic.Field(alias="evalData"),
    ] = None
    field: typing.Optional[NlpSemanticParsingModelsDialogReferentsListSelection] = pydantic.Field(default=None)
    """
    The field mentioned in the user's utterance, if any.
    """

    index: typing.Optional[int] = pydantic.Field(default=None)
    """
    Used for a grammar mention of an index.
    """

    next: typing.Optional["NlpSemanticParsingModelsDialogReferentsDialogReferents"] = pydantic.Field(default=None)
    """
    Represents a tied referent in a different field of the same label
    """

    selection: typing.Optional[typing.List[NlpSemanticParsingModelsDialogReferentsListSelection]] = pydantic.Field(
        default=None
    )
    """
    The requested value(s) for selection from a list of alternatives.
    """

    task_mention: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSemanticParsingModelsDialogReferentsListSelection]],
        FieldMetadata(alias="taskMention"),
        pydantic.Field(
            alias="taskMention",
            description='Set when the user\'s utterance refers to the (an) overall task/goal of the dialog (e.g. "the meeting starts at 10 am" mentions the goal, "meeting"). The field is repeated in case the user ambiguously identifies a task (two tasks named \'meeting\').',
        ),
    ] = None
    """
    Set when the user's utterance refers to the (an) overall task/goal of the dialog (e.g. "the meeting starts at 10 am" mentions the goal, "meeting"). The field is repeated in case the user ambiguously identifies a task (two tasks named 'meeting').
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
    NlpSemanticParsingModelsDialogReferentsDialogReferents,
    NlpSemanticParsingAnnotationEvalData=NlpSemanticParsingAnnotationEvalData,
)
