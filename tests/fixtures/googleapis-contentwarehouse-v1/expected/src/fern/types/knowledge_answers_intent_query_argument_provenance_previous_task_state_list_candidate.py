

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class KnowledgeAnswersIntentQueryArgumentProvenancePreviousTaskStateListCandidate(UniversalBaseModel):
    """
    The value is carried over from a field_candidate in a DialogIntentState. For example: U: Send a message to John. G: Which John do you want to message? U: John A. [ListPresentationIntent(contact_disambiguation.person=0)] On the second user query, the "contact_disambiguation.person" argument would have a provenance of PREVIOUS_TASK_STATE_LIST_CANDIDATE.
    """

    candidate_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="candidateIndex"),
        pydantic.Field(
            alias="candidateIndex",
            description="The presented_index of the field_candidate in the DialogIntentState field_signals that the argument corresponds to.",
        ),
    ] = None
    """
    The presented_index of the field_candidate in the DialogIntentState field_signals that the argument corresponds to.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
