

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sync_topology_source_result_snapshot_graph import SyncTopologySourceResultSnapshotGraph
from .sync_topology_source_result_snapshot_status import SyncTopologySourceResultSnapshotStatus


class SyncTopologySourceResultSnapshot(UniversalBaseModel):
    status: SyncTopologySourceResultSnapshotStatus
    status_message: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="statusMessage"), pydantic.Field(alias="statusMessage")
    ] = None
    captured_at: typing_extensions.Annotated[int, FieldMetadata(alias="capturedAt"), pydantic.Field(alias="capturedAt")]
    warnings: typing.Optional[typing.List[str]] = None
    graph: typing.Optional[SyncTopologySourceResultSnapshotGraph] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
