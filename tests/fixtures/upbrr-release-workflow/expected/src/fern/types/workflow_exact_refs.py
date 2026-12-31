

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .description_set_ref import DescriptionSetRef
from .dupe_assessment_ref import DupeAssessmentRef
from .media_artifact_set_ref import MediaArtifactSetRef
from .release_snapshot_ref import ReleaseSnapshotRef
from .tracker_approval_snapshot_ref import TrackerApprovalSnapshotRef
from .tracker_preflight_assessment_ref import TrackerPreflightAssessmentRef
from .tracker_release_projection_set_ref import TrackerReleaseProjectionSetRef
from .upload_dry_run_result_ref import UploadDryRunResultRef
from .upload_result_ref import UploadResultRef


class WorkflowExactRefs(UniversalBaseModel):
    descriptions: typing.Optional[DescriptionSetRef] = None
    dry_run: typing_extensions.Annotated[
        typing.Optional[UploadDryRunResultRef], FieldMetadata(alias="dryRun"), pydantic.Field(alias="dryRun")
    ] = None
    dupes: typing.Optional[DupeAssessmentRef] = None
    media: typing.Optional[MediaArtifactSetRef] = None
    preflight: typing.Optional[TrackerPreflightAssessmentRef] = None
    projections: typing.Optional[TrackerReleaseProjectionSetRef] = None
    release: typing.Optional[ReleaseSnapshotRef] = None
    tracker_approval: typing_extensions.Annotated[
        typing.Optional[TrackerApprovalSnapshotRef],
        FieldMetadata(alias="trackerApproval"),
        pydantic.Field(alias="trackerApproval"),
    ] = None
    upload_result: typing_extensions.Annotated[
        typing.Optional[UploadResultRef], FieldMetadata(alias="uploadResult"), pydantic.Field(alias="uploadResult")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
