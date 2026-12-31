

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .snapshot import Snapshot
from .topology_observation import TopologyObservation


class DataSourceScanResult(UniversalBaseModel):
    snapshot: Snapshot
    observation: typing.Optional[TopologyObservation] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
