

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .proto2bridge_message_set import Proto2BridgeMessageSet


class NlpSaftSemanticNodeArc(UniversalBaseModel):
    """
    An arc contained by a source node pointing to a destination node in a directed acyclic graph.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-readable description of this arc's type (for display purposes).
    """

    implicit: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates the arc is for an implicit semantic relation between nodes, for example one that does not correspond to a grammatical relation in the text.
    """

    info: typing.Optional[Proto2BridgeMessageSet] = pydantic.Field(default=None)
    """
    Application-specific information about this arc.
    """

    semantic_node: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="semanticNode"),
        pydantic.Field(alias="semanticNode", description="Index of the semantic node pointed to by this arc."),
    ] = None
    """
    Index of the semantic node pointed to by this arc.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Arc type (akin to an edge label, or semantic operator).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
