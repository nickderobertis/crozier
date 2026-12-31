

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .stage_status import StageStatus
from .tracker_preflight_assessment_id import TrackerPreflightAssessmentId
from .tracker_preflight_result import TrackerPreflightResult
from .tracker_release_projection_set_ref import TrackerReleaseProjectionSetRef
from .tracker_runtime_snapshot_ref import TrackerRuntimeSnapshotRef
from .workflow_execution_mode import WorkflowExecutionMode
from .workflow_fingerprint import WorkflowFingerprint
from .workflow_id import WorkflowId
from .workflow_revision import WorkflowRevision


class TrackerPreflightAssessment(UniversalBaseModel):
    created_at: typing_extensions.Annotated[str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    execution_mode: typing_extensions.Annotated[
        typing.Optional[WorkflowExecutionMode],
        FieldMetadata(alias="executionMode"),
        pydantic.Field(alias="executionMode"),
    ] = None
    expires_at: typing_extensions.Annotated[str, FieldMetadata(alias="expiresAt"), pydantic.Field(alias="expiresAt")]
    id: TrackerPreflightAssessmentId
    input_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="inputFingerprint"), pydantic.Field(alias="inputFingerprint")
    ]
    projection_set: typing_extensions.Annotated[
        TrackerReleaseProjectionSetRef, FieldMetadata(alias="projectionSet"), pydantic.Field(alias="projectionSet")
    ]
    results: typing.List[TrackerPreflightResult]
    revision: WorkflowRevision
    runtime: TrackerRuntimeSnapshotRef
    status: StageStatus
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
