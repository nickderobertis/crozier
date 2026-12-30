

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .knowledge_answers_intent_query_personal_entity_entity_relationship import (
    KnowledgeAnswersIntentQueryPersonalEntityEntityRelationship,
)


class KnowledgeAnswersIntentQueryPersonalEntity(UniversalBaseModel):
    """
    A message encapsulating all "/collection/personal_memory" annotations from QRef annotator. These annotations are present in personal_summary_node_child proto field of input QRefAnnotation proto. NEXT ID TO USE: 5
    """

    attribute_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="attributeId"),
        pydantic.Field(alias="attributeId", description="Attribute ID of a personal_summary_node_child."),
    ] = None
    """
    Attribute ID of a personal_summary_node_child.
    """

    entity_relationship: typing_extensions.Annotated[
        typing.Optional[typing.List[KnowledgeAnswersIntentQueryPersonalEntityEntityRelationship]],
        FieldMetadata(alias="entityRelationship"),
        pydantic.Field(alias="entityRelationship"),
    ] = None
    freebase_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="freebaseMid"),
        pydantic.Field(alias="freebaseMid", description="The mid of the entity in freebase associated with this span."),
    ] = None
    """
    The mid of the entity in freebase associated with this span.
    """

    personal_entity_child: typing_extensions.Annotated[
        typing.Optional[typing.List["KnowledgeAnswersIntentQueryPersonalEntity"]],
        FieldMetadata(alias="personalEntityChild"),
        pydantic.Field(
            alias="personalEntityChild",
            description="Every PersonalEntity might itself rescursively contain related Personal Entities, e.g. for, \"my father's mother\" a parent Personal Entity for 'Mother()' contains a child Personal Entity of the form 'Mother(Myself)'.",
        ),
    ] = None
    """
    Every PersonalEntity might itself rescursively contain related Personal Entities, e.g. for, "my father's mother" a parent Personal Entity for 'Mother()' contains a child Personal Entity of the form 'Mother(Myself)'.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(KnowledgeAnswersIntentQueryPersonalEntity)
