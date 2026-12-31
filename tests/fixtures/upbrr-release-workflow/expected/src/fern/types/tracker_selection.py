

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tracker_catalog_snapshot_ref import TrackerCatalogSnapshotRef
from .tracker_id import TrackerId
from .tracker_runtime_snapshot_ref import TrackerRuntimeSnapshotRef
from .tracker_selection_id import TrackerSelectionId
from .workflow_fingerprint import WorkflowFingerprint
from .workflow_id import WorkflowId
from .workflow_revision import WorkflowRevision


class TrackerSelection(UniversalBaseModel):
    catalog: TrackerCatalogSnapshotRef
    created_at: typing_extensions.Annotated[str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    fingerprint: WorkflowFingerprint
    id: TrackerSelectionId
    revision: WorkflowRevision
    runtime: TrackerRuntimeSnapshotRef
    tracker_ids: typing_extensions.Annotated[
        typing.List[TrackerId], FieldMetadata(alias="trackerIds"), pydantic.Field(alias="trackerIds")
    ]
    workflow_id: typing_extensions.Annotated[
        WorkflowId, FieldMetadata(alias="workflowId"), pydantic.Field(alias="workflowId")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
