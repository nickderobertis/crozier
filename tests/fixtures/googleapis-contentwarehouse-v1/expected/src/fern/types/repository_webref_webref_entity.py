

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .repository_webref_entity_annotations import RepositoryWebrefEntityAnnotations
from .repository_webref_entity_join import RepositoryWebrefEntityJoin
from .repository_webref_webref_entity_collections import RepositoryWebrefWebrefEntityCollections
from .repository_webref_webref_entity_id import RepositoryWebrefWebrefEntityId
from .repository_webref_webref_entity_relationship import RepositoryWebrefWebrefEntityRelationship


class RepositoryWebrefWebrefEntity(UniversalBaseModel):
    """
    All information about a single entity available to WebRef. Next available tag: 7
    """

    annotated_relationship: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefWebrefEntityRelationship]],
        FieldMetadata(alias="annotatedRelationship"),
        pydantic.Field(
            alias="annotatedRelationship",
            description="Information about links (e.g. implications) between the annotated entities.",
        ),
    ] = None
    """
    Information about links (e.g. implications) between the annotated entities.
    """

    annotations: typing.Optional[RepositoryWebrefEntityAnnotations] = pydantic.Field(default=None)
    """
    All annotations of this entity on the given document.
    """

    collections: typing.Optional[RepositoryWebrefWebrefEntityCollections] = pydantic.Field(default=None)
    """
    Information about the collections of this entity.
    """

    entity_join: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefEntityJoin],
        FieldMetadata(alias="entityJoin"),
        pydantic.Field(
            alias="entityJoin",
            description="Metadata and raw signals used by the annotator. Intended for internal use. Steer clear of adding new dependencies on fields in this proto, especially external dependencies. If you are a Refx client and would like to consume entity metadata, consider querying TopicServer instead.",
        ),
    ] = None
    """
    Metadata and raw signals used by the annotator. Intended for internal use. Steer clear of adding new dependencies on fields in this proto, especially external dependencies. If you are a Refx client and would like to consume entity metadata, consider querying TopicServer instead.
    """

    id: typing.Optional[RepositoryWebrefWebrefEntityId] = pydantic.Field(default=None)
    """
    An identifier (usually a MID) for the entity. Consider using GetWebrefEntityMid() in the adjacent webref-entities-util.h to read this.
    """

    mrf: typing.Optional[typing.List["KnowledgeAnswersIntentQueryArgument"]] = pydantic.Field(default=None)
    """
    MRF equivalent representations of this entity as a compound, one for each unique MRF representation. Populated for compounds. Each MRF expression contains a minimum FunctionCall structure wrapped in a nameless Argument without signals and range data. This is not meant to be directly usable as MRF, use QueryJoinToMeaningStructConverter to expand it into a usable form. References to entities are made as component_reference ArgumentValue. Each compound Mention of this entity (not all of its mentions need be compounds, some may be plain entity mentions) have one or more compound_value fields claiming these MRF expressions via their mrf_index. The compound_value has nested components, one for each unique component_reference.index in the MRF expression. The processing expectation is that each ArgumentValue which has a component_reference has its contents discarded and replaced with the MRF for the target entity and mention named by the compound_value.component. If the target is not a compound, the ArgumentValue becomes a simple mid value and the signals are taken from the entity and the mention. If the target is a compound itself, the expansion continues recursively. If the target is a compound with multiple MRFs, a cartesian product of recursive expansions may need to be produced. Along with the component_reference we also emit an example value, but this is purely for human consumption so it's easier to understand what the full compound is like. The processing expectation remains that the ArgumentValue containing a component_reference is completely discarded and rebuilt with the reference target value. If the target has more than one MRF expression, it's not specified which one will be used as an example, except that the choice is guaranteed to be deterministic from run to run.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .knowledge_answers_intent_query_argument import KnowledgeAnswersIntentQueryArgument
from .knowledge_answers_intent_query_argument_value import KnowledgeAnswersIntentQueryArgumentValue
from .knowledge_answers_intent_query_function_call import KnowledgeAnswersIntentQueryFunctionCall
from .knowledge_answers_intent_query_function_call_signals import KnowledgeAnswersIntentQueryFunctionCallSignals
from .knowledge_answers_intent_query_sensitive_argument_value_guard import (
    KnowledgeAnswersIntentQuerySensitiveArgumentValueGuard,
)

update_forward_refs(
    RepositoryWebrefWebrefEntity,
    KnowledgeAnswersIntentQueryArgument=KnowledgeAnswersIntentQueryArgument,
    KnowledgeAnswersIntentQueryArgumentValue=KnowledgeAnswersIntentQueryArgumentValue,
    KnowledgeAnswersIntentQueryFunctionCall=KnowledgeAnswersIntentQueryFunctionCall,
    KnowledgeAnswersIntentQueryFunctionCallSignals=KnowledgeAnswersIntentQueryFunctionCallSignals,
    KnowledgeAnswersIntentQuerySensitiveArgumentValueGuard=KnowledgeAnswersIntentQuerySensitiveArgumentValueGuard,
)
