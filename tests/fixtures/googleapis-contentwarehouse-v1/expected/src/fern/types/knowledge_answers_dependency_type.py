

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_container_type import KnowledgeAnswersContainerType
from .knowledge_answers_intersect_type import KnowledgeAnswersIntersectType
from .knowledge_answers_same_type import KnowledgeAnswersSameType
from .knowledge_answers_union_type import KnowledgeAnswersUnionType
from .nlp_meaning_component_specific_contracts import NlpMeaningComponentSpecificContracts
from .nlp_meaning_meaning_remodelings import NlpMeaningMeaningRemodelings


class KnowledgeAnswersDependencyType(UniversalBaseModel):
    component_specific_contracts: typing_extensions.Annotated[
        typing.Optional[NlpMeaningComponentSpecificContracts],
        FieldMetadata(alias="componentSpecificContracts"),
        pydantic.Field(
            alias="componentSpecificContracts",
            description="Contains data about the contracts that this ValueType level is available for. For more information see go/contract-based-conformance.",
        ),
    ] = None
    """
    Contains data about the contracts that this ValueType level is available for. For more information see go/contract-based-conformance.
    """

    container_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersContainerType],
        FieldMetadata(alias="containerType"),
        pydantic.Field(alias="containerType"),
    ] = None
    intersect_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntersectType],
        FieldMetadata(alias="intersectType"),
        pydantic.Field(alias="intersectType"),
    ] = None
    remodelings: typing.Optional[NlpMeaningMeaningRemodelings] = pydantic.Field(default=None)
    """
    Contains data about current schema remodelings at this ValueType level. For more information see go/meaning-remodeling-framework.
    """

    same_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersSameType], FieldMetadata(alias="sameType"), pydantic.Field(alias="sameType")
    ] = None
    union_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersUnionType], FieldMetadata(alias="unionType"), pydantic.Field(alias="unionType")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
