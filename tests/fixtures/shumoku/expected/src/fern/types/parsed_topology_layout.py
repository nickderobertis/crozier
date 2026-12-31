

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .parsed_topology_layout_bounds import ParsedTopologyLayoutBounds
from .parsed_topology_layout_nodes_value import ParsedTopologyLayoutNodesValue


class ParsedTopologyLayout(UniversalBaseModel):
    nodes: typing.Dict[str, ParsedTopologyLayoutNodesValue]
    bounds: ParsedTopologyLayoutBounds

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
