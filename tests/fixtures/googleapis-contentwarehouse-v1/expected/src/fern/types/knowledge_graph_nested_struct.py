

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class KnowledgeGraphNestedStruct(UniversalBaseModel):
    """
    A nested struct is a recursive tree structure for storing a set of triples. more info can be found at go/nested-struct-primer
    """

    predicate_objs: typing_extensions.Annotated[
        typing.Optional[typing.List["KnowledgeGraphNestedStructPredicateObjs"]],
        FieldMetadata(alias="predicateObjs"),
        pydantic.Field(alias="predicateObjs", description="predicate_objs.pred should be unique within the list."),
    ] = None
    """
    predicate_objs.pred should be unique within the list.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .knowledge_graph_nested_struct_predicate_objs import KnowledgeGraphNestedStructPredicateObjs
from .knowledge_graph_triple_obj import KnowledgeGraphTripleObj

update_forward_refs(
    KnowledgeGraphNestedStruct,
    KnowledgeGraphNestedStructPredicateObjs=KnowledgeGraphNestedStructPredicateObjs,
    KnowledgeGraphTripleObj=KnowledgeGraphTripleObj,
)
