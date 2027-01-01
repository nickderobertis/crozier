

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .network_graph import NetworkGraph


class TopologyView(UniversalBaseModel):
    id: str
    name: str
    graph: NetworkGraph
    resolved: typing.Optional[typing.Dict[str, typing.Any]] = None
    stale: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
