

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class KnowledgeGraphQualifier(UniversalBaseModel):
    """
    A qualifier represents an extra piece of context about an assertion/fact. See go/qualifiers-in-kg for more details.
    """

    pred: typing.Optional[str] = pydantic.Field(default=None)
    """
    The qualifier pred must be a qualifier property defined in KG schema as applying to the predicate of the triple this qualifier is attached to.
    """

    value: typing.Optional["KnowledgeGraphTripleObj"] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .knowledge_graph_nested_struct import KnowledgeGraphNestedStruct
from .knowledge_graph_nested_struct_predicate_objs import KnowledgeGraphNestedStructPredicateObjs
from .knowledge_graph_triple_obj import KnowledgeGraphTripleObj

update_forward_refs(
    KnowledgeGraphQualifier,
    KnowledgeGraphNestedStruct=KnowledgeGraphNestedStruct,
    KnowledgeGraphNestedStructPredicateObjs=KnowledgeGraphNestedStructPredicateObjs,
    KnowledgeGraphTripleObj=KnowledgeGraphTripleObj,
)
