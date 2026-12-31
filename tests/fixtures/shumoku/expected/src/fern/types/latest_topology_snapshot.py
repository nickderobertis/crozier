

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .latest_topology_snapshot_graph import LatestTopologySnapshotGraph
from .latest_topology_snapshot_status import LatestTopologySnapshotStatus


class LatestTopologySnapshot(UniversalBaseModel):
    graph: typing.Optional[LatestTopologySnapshotGraph] = None
    captured_at: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="capturedAt"), pydantic.Field(alias="capturedAt")
    ] = None
    status: typing.Optional[LatestTopologySnapshotStatus] = None
    observation_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="observationId"), pydantic.Field(alias="observationId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
