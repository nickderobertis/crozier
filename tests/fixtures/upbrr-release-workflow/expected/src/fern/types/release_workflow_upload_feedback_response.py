

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .release_workflow_upload_approval import ReleaseWorkflowUploadApproval
from .release_workflow_upload_confirmation import ReleaseWorkflowUploadConfirmation
from .release_workflow_upload_duplicate_review import ReleaseWorkflowUploadDuplicateReview
from .release_workflow_upload_feedback_kind import ReleaseWorkflowUploadFeedbackKind
from .release_workflow_upload_metadata_selection import ReleaseWorkflowUploadMetadataSelection
from .release_workflow_upload_playlist_selection import ReleaseWorkflowUploadPlaylistSelection
from .release_workflow_upload_questionnaire import ReleaseWorkflowUploadQuestionnaire
from .release_workflow_upload_reconciliation import ReleaseWorkflowUploadReconciliation
from .release_workflow_upload_reprepare import ReleaseWorkflowUploadReprepare
from .release_workflow_upload_tracker_approval import ReleaseWorkflowUploadTrackerApproval
from .release_workflow_upload_tracker_authentication import ReleaseWorkflowUploadTrackerAuthentication
from .release_workflow_upload_tracker_input import ReleaseWorkflowUploadTrackerInput
from .release_workflow_upload_two_factor import ReleaseWorkflowUploadTwoFactor


class ReleaseWorkflowUploadFeedbackResponse(UniversalBaseModel):
    duplicate_review: typing_extensions.Annotated[
        typing.Optional[ReleaseWorkflowUploadDuplicateReview],
        FieldMetadata(alias="duplicateReview"),
        pydantic.Field(alias="duplicateReview"),
    ] = None
    kind: ReleaseWorkflowUploadFeedbackKind
    metadata_selection: typing_extensions.Annotated[
        typing.Optional[ReleaseWorkflowUploadMetadataSelection],
        FieldMetadata(alias="metadataSelection"),
        pydantic.Field(alias="metadataSelection"),
    ] = None
    playlist_selection: typing_extensions.Annotated[
        typing.Optional[ReleaseWorkflowUploadPlaylistSelection],
        FieldMetadata(alias="playlistSelection"),
        pydantic.Field(alias="playlistSelection"),
    ] = None
    questionnaire: typing.Optional[ReleaseWorkflowUploadQuestionnaire] = None
    reconciliation: typing.Optional[ReleaseWorkflowUploadReconciliation] = None
    reprepare: typing.Optional[ReleaseWorkflowUploadReprepare] = None
    rescan_confirmation: typing_extensions.Annotated[
        typing.Optional[ReleaseWorkflowUploadConfirmation],
        FieldMetadata(alias="rescanConfirmation"),
        pydantic.Field(alias="rescanConfirmation"),
    ] = None
    rule_authorization: typing_extensions.Annotated[
        typing.Optional[ReleaseWorkflowUploadConfirmation],
        FieldMetadata(alias="ruleAuthorization"),
        pydantic.Field(alias="ruleAuthorization"),
    ] = None
    tracker_approval: typing_extensions.Annotated[
        typing.Optional[ReleaseWorkflowUploadTrackerApproval],
        FieldMetadata(alias="trackerApproval"),
        pydantic.Field(alias="trackerApproval"),
    ] = None
    tracker_authentication: typing_extensions.Annotated[
        typing.Optional[ReleaseWorkflowUploadTrackerAuthentication],
        FieldMetadata(alias="trackerAuthentication"),
        pydantic.Field(alias="trackerAuthentication"),
    ] = None
    tracker_input: typing_extensions.Annotated[
        typing.Optional[ReleaseWorkflowUploadTrackerInput],
        FieldMetadata(alias="trackerInput"),
        pydantic.Field(alias="trackerInput"),
    ] = None
    tracker_preparation: typing_extensions.Annotated[
        typing.Optional[ReleaseWorkflowUploadConfirmation],
        FieldMetadata(alias="trackerPreparation"),
        pydantic.Field(alias="trackerPreparation"),
    ] = None
    two_factor: typing_extensions.Annotated[
        typing.Optional[ReleaseWorkflowUploadTwoFactor],
        FieldMetadata(alias="twoFactor"),
        pydantic.Field(alias="twoFactor"),
    ] = None
    upload_approval: typing_extensions.Annotated[
        typing.Optional[ReleaseWorkflowUploadApproval],
        FieldMetadata(alias="uploadApproval"),
        pydantic.Field(alias="uploadApproval"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
