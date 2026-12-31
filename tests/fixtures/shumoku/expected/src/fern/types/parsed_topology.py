

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .network_graph import NetworkGraph
from .parsed_topology_layout import ParsedTopologyLayout


class ParsedTopology(UniversalBaseModel):
    id: str
    name: str
    graph: NetworkGraph
    layout: ParsedTopologyLayout
    metrics: typing.Dict[str, typing.Any]
    metrics_source_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="metricsSourceId"), pydantic.Field(alias="metricsSourceId")
    ] = None
    mapping: typing.Optional[typing.Dict[str, typing.Any]] = None
    stale: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
