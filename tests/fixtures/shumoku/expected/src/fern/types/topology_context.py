

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .topology_context_edges_item import TopologyContextEdgesItem
from .topology_context_nodes_item import TopologyContextNodesItem


class TopologyContext(UniversalBaseModel):
    id: str
    name: str
    nodes: typing.List[TopologyContextNodesItem]
    edges: typing.List[TopologyContextEdgesItem]
    subgraphs: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None
    metrics: typing.Dict[str, typing.Any]
    metrics_source_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="metricsSourceId"), pydantic.Field(alias="metricsSourceId")
    ] = None
    mapping: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
