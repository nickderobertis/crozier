

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nlp_saft_phrase import NlpSaftPhrase
from .nlp_saft_semantic_node_arc import NlpSaftSemanticNodeArc
from .nlp_saft_semantic_node_kind import NlpSaftSemanticNodeKind
from .proto2bridge_message_set import Proto2BridgeMessageSet


class NlpSaftSemanticNode(UniversalBaseModel):
    """
    Semantic node for annotating semantic constructions in documents. A set of SemanticNode instances represents a directed acyclic graph with an adjacency list representation. Each node can optionally be connected to some existing type system, such as PropBank. Each node can optionally be connected to one or more concrete elements in a SAFT document, specifically, an entity mention, a measure and/or a token span (Phrase). Next available id: 23
    """

    arc: typing.Optional[typing.List[NlpSaftSemanticNodeArc]] = pydantic.Field(default=None)
    """
    The arcs from this node. For example, if this node is the root of a subgraph representing a predicate-argument structure, this node will typically refer to the predicate, and there will typically be one arc per argument.
    """

    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    Confidence score for the annotation.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-readable description of the information in the subgraph represented by this node. This field is only meant for display purposes.
    """

    entity: typing.Optional[int] = pydantic.Field(default=None)
    """
    The entity and mention fields specify a unique entity mention referred to by this semantic node.
    """

    implicit: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates whether the semantic node is not explicit (grounded) in the text (e.g. pro-drop for a text author or an implicit predicate node for interpreting a compound noun), rather than any explicit phrase or text inside the document.
    """

    info: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    Application-specific information about this node.
    """

    kind: typing.Optional[NlpSaftSemanticNodeKind] = pydantic.Field(default=None)
    """
    Encodes the kind of this node and, possibly, the entire subgraph rooted at this node. For example, if this node represents a predicate-argument structure in PropBank, then this node's kind will be PROPBANK, its phrase field will be set to correspond to the span of tokens corresponding to the predicate (such as a verb) and it will have one arc per argument. If the kind is MONOTONIC this node corresponds to a semantic graph node, and arcs correspond to semantic graph edges outgoing from the node. If the kind field is not set, then this node is not directly connected to any type system. In such a case, this node may still optionally have a concrete "payload" in the form of references to an entity mention, measure or span of tokens (Phrase) in a SAFT document. The values or existence of the kind field need not be identical in any subgraph. For example, even if this node's kind field is not set, it may still be the destination node of an arc from some other node whose kind field is set.
    """

    measure: typing.Optional[int] = pydantic.Field(default=None)
    """
    The index of the measure referred to by this semantic node.
    """

    mention: typing.Optional[int] = None
    phrase: typing.Optional[NlpSaftPhrase] = pydantic.Field(default=None)
    """
    Phrase (span of text) for this node. This field does not need to be set, but if it is, this node has a textual "payload" corresponding to the specified token span. For example, if this node is the root of a subgraph corresponding to a predicate-argument structure, then the phrase field will be set to be the span of tokens corresponding to the predicate (e.g., a verb).
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Arbitrary type string for this semantic node, or for the subgraph rooted at this node. This type string might come from an external resource, type system or ontology that contains a predefined set of types.
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    Arbitrary value string for this semantic node.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
