

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .graph_edge import GraphEdge
from .graph_node import GraphNode


class EventConfigBaseEntityGraph(UniversalBaseModel):
    """
    Optional entity graph definition for resolving related entities
    """

    nodes: typing.List[GraphNode] = pydantic.Field()
    """
    List of node definitions in the graph
    """

    edges: typing.List[GraphEdge] = pydantic.Field()
    """
    List of edge definitions connecting nodes
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
