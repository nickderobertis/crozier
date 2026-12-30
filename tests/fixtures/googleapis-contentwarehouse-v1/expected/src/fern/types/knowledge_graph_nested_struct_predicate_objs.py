

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class KnowledgeGraphNestedStructPredicateObjs(UniversalBaseModel):
    objs: typing.Optional[typing.List["KnowledgeGraphTripleObj"]] = None
    pred: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .knowledge_graph_nested_struct import KnowledgeGraphNestedStruct
from .knowledge_graph_triple_obj import KnowledgeGraphTripleObj

update_forward_refs(
    KnowledgeGraphNestedStructPredicateObjs,
    KnowledgeGraphNestedStruct=KnowledgeGraphNestedStruct,
    KnowledgeGraphTripleObj=KnowledgeGraphTripleObj,
)
