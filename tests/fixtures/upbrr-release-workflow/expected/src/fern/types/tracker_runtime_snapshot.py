

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tracker_catalog_snapshot_ref import TrackerCatalogSnapshotRef
from .tracker_runtime_entry import TrackerRuntimeEntry
from .tracker_runtime_snapshot_id import TrackerRuntimeSnapshotId
from .workflow_fingerprint import WorkflowFingerprint
from .workflow_revision import WorkflowRevision


class TrackerRuntimeSnapshot(UniversalBaseModel):
    catalog: TrackerCatalogSnapshotRef
    created_at: typing_extensions.Annotated[str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    fingerprint: WorkflowFingerprint
    id: TrackerRuntimeSnapshotId
    revision: WorkflowRevision
    runtime_generation: typing_extensions.Annotated[
        str, FieldMetadata(alias="runtimeGeneration"), pydantic.Field(alias="runtimeGeneration")
    ]
    trackers: typing.List[TrackerRuntimeEntry]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
