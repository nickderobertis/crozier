

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .description_set import DescriptionSet
from .dupe_assessment import DupeAssessment
from .input_readiness_snapshot import InputReadinessSnapshot
from .media_artifact_set import MediaArtifactSet
from .operation import Operation
from .release_corrections_snapshot import ReleaseCorrectionsSnapshot
from .release_fact_instruction_snapshot import ReleaseFactInstructionSnapshot
from .release_snapshot import ReleaseSnapshot
from .release_workflow import ReleaseWorkflow
from .tracker_approval_snapshot import TrackerApprovalSnapshot
from .tracker_catalog_snapshot import TrackerCatalogSnapshot
from .tracker_preflight_assessment import TrackerPreflightAssessment
from .tracker_projection_instruction_snapshot import TrackerProjectionInstructionSnapshot
from .tracker_release_projection_set import TrackerReleaseProjectionSet
from .tracker_runtime_snapshot import TrackerRuntimeSnapshot
from .tracker_selection import TrackerSelection
from .upload_dry_run_result import UploadDryRunResult
from .upload_result import UploadResult
from .workflow_continuation import WorkflowContinuation


class ReleaseWorkflowCurrent(UniversalBaseModel):
    catalog: typing.Optional[TrackerCatalogSnapshot] = None
    continuation: WorkflowContinuation
    corrections: typing.Optional[ReleaseCorrectionsSnapshot] = None
    descriptions: typing.Optional[DescriptionSet] = None
    dry_run: typing_extensions.Annotated[
        typing.Optional[UploadDryRunResult], FieldMetadata(alias="dryRun"), pydantic.Field(alias="dryRun")
    ] = None
    dupes: typing.Optional[DupeAssessment] = None
    fact_instructions: typing_extensions.Annotated[
        typing.Optional[ReleaseFactInstructionSnapshot],
        FieldMetadata(alias="factInstructions"),
        pydantic.Field(alias="factInstructions"),
    ] = None
    input_readiness: typing_extensions.Annotated[
        typing.Optional[InputReadinessSnapshot],
        FieldMetadata(alias="inputReadiness"),
        pydantic.Field(alias="inputReadiness"),
    ] = None
    media: typing.Optional[MediaArtifactSet] = None
    operation: typing.Optional[Operation] = None
    preflight: typing.Optional[TrackerPreflightAssessment] = None
    projection_instructions: typing_extensions.Annotated[
        typing.Optional[TrackerProjectionInstructionSnapshot],
        FieldMetadata(alias="projectionInstructions"),
        pydantic.Field(alias="projectionInstructions"),
    ] = None
    projections: typing.Optional[TrackerReleaseProjectionSet] = None
    release: typing.Optional[ReleaseSnapshot] = None
    runtime: typing.Optional[TrackerRuntimeSnapshot] = None
    selection: typing.Optional[TrackerSelection] = None
    tracker_approval: typing_extensions.Annotated[
        typing.Optional[TrackerApprovalSnapshot],
        FieldMetadata(alias="trackerApproval"),
        pydantic.Field(alias="trackerApproval"),
    ] = None
    upload_result: typing_extensions.Annotated[
        typing.Optional[UploadResult], FieldMetadata(alias="uploadResult"), pydantic.Field(alias="uploadResult")
    ] = None
    workflow: ReleaseWorkflow

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
