

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .knowledge_graph_qualifier_set import KnowledgeGraphQualifierSet
from .knowledge_graph_triple_provenance import KnowledgeGraphTripleProvenance


class KnowledgeGraphTriple(UniversalBaseModel):
    """
    A Triple is a representation of data with a Subject, a Predicate, and an Object, For example: (Triple, IS-A, "data representation"). Triples are a very good representation of data where the relationship between data points is significant, because the Object of a Triple can be the Subject of another Triple: (Triple, HAS-A, Subject) (Subject, IS-A, "Term of a proposition") The ease with which Triples can represent relationships makes them an excellent candidate for representing graphs. Next id: 21
    """

    is_negation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isNegation"),
        pydantic.Field(
            alias="isNegation",
            description="If is_negation is set to true then this triple is considered a statement that the fact is false. This allows for the storage of both what we know to be true and what we know to be false.",
        ),
    ] = None
    """
    If is_negation is set to true then this triple is considered a statement that the fact is false. This allows for the storage of both what we know to be true and what we know to be false.
    """

    obj: typing.Optional["KnowledgeGraphTripleObj"] = pydantic.Field(default=None)
    """
    obj is the value of a relationship.
    """

    pred: typing.Optional[str] = pydantic.Field(default=None)
    """
    pred is an arbitrary node id representing the predicate (name) of a graph relationship.
    """

    provenance: typing.Optional[typing.List[KnowledgeGraphTripleProvenance]] = None
    qualifier_sets: typing_extensions.Annotated[
        typing.Optional[typing.List[KnowledgeGraphQualifierSet]],
        FieldMetadata(alias="qualifierSets"),
        pydantic.Field(
            alias="qualifierSets",
            description="WARNING: This is currently defined for experimentation purposes only. Please do not set. Data set in this field will not be published to any systems downstream of Livegraph. Together with the SPO of this triple, each qualifier set here represents a different logical assertion/fact.",
        ),
    ] = None
    """
    WARNING: This is currently defined for experimentation purposes only. Please do not set. Data set in this field will not be published to any systems downstream of Livegraph. Together with the SPO of this triple, each qualifier set here represents a different logical assertion/fact.
    """

    sub: typing.Optional[str] = pydantic.Field(default=None)
    """
    sub is an arbitrary node id representing the source entity of a graph relationship.
    """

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
    KnowledgeGraphTriple,
    KnowledgeGraphNestedStruct=KnowledgeGraphNestedStruct,
    KnowledgeGraphNestedStructPredicateObjs=KnowledgeGraphNestedStructPredicateObjs,
    KnowledgeGraphTripleObj=KnowledgeGraphTripleObj,
)
