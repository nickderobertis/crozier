

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .sync_topology_source_result_snapshot import SyncTopologySourceResultSnapshot
from .topology_observation import TopologyObservation


class SyncTopologySourceResult(UniversalBaseModel):
    observation: TopologyObservation
    snapshot: SyncTopologySourceResultSnapshot

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
