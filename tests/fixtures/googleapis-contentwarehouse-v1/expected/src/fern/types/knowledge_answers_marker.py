

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_marker_command import KnowledgeAnswersMarkerCommand
from .knowledge_answers_marker_open_question import KnowledgeAnswersMarkerOpenQuestion
from .knowledge_answers_marker_polar_question import KnowledgeAnswersMarkerPolarQuestion
from .knowledge_answers_marker_state_of_affairs import KnowledgeAnswersMarkerStateOfAffairs


class KnowledgeAnswersMarker(UniversalBaseModel):
    """
    A Marker specifies a Meaning Expression's (i.e. intent FunctionCall) purpose. NOTE: Markers always impact go/intent-resolution semantics.
    """

    command: typing.Optional[KnowledgeAnswersMarkerCommand] = None
    open_question: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersMarkerOpenQuestion],
        FieldMetadata(alias="openQuestion"),
        pydantic.Field(alias="openQuestion"),
    ] = None
    polar_question: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersMarkerPolarQuestion],
        FieldMetadata(alias="polarQuestion"),
        pydantic.Field(alias="polarQuestion"),
    ] = None
    state_of_affairs: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersMarkerStateOfAffairs],
        FieldMetadata(alias="stateOfAffairs"),
        pydantic.Field(alias="stateOfAffairs"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
