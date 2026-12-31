



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .active_input_snapshot import ActiveInputSnapshot
    from .active_input_state import ActiveInputState
    from .ani_list_airing_episode import AniListAiringEpisode
    from .ani_list_external_link import AniListExternalLink
    from .ani_list_metadata import AniListMetadata
    from .ani_list_studio import AniListStudio
    from .ani_list_tag import AniListTag
    from .ani_list_trailer import AniListTrailer
    from .api_error_response import ApiErrorResponse
    from .attach_release_workflow_media_request import AttachReleaseWorkflowMediaRequest
    from .bluray_disc_spec import BlurayDiscSpec
    from .bluray_image import BlurayImage
    from .bluray_metadata import BlurayMetadata
    from .bluray_playback_spec import BlurayPlaybackSpec
    from .bluray_release_candidate import BlurayReleaseCandidate
    from .bluray_specs import BluraySpecs
    from .bluray_video_spec import BlurayVideoSpec
    from .cancel_release_workflow_request import CancelReleaseWorkflowRequest
    from .canonical_category import CanonicalCategory
    from .client_injection_outcome import ClientInjectionOutcome
    from .client_injection_retry_ref import ClientInjectionRetryRef
    from .client_overrides import ClientOverrides
    from .client_search_policy import ClientSearchPolicy
    from .content_binding import ContentBinding
    from .continue_release_workflow_request import ContinueReleaseWorkflowRequest
    from .correction_confirmation import CorrectionConfirmation
    from .correction_field import CorrectionField
    from .correction_field_ref import CorrectionFieldRef
    from .create_release_workflow_upload_request import CreateReleaseWorkflowUploadRequest
    from .delete_release_workflow_media_request import DeleteReleaseWorkflowMediaRequest
    from .description_instructions import DescriptionInstructions
    from .description_override_input import DescriptionOverrideInput
    from .description_override_mutation import DescriptionOverrideMutation
    from .description_set import DescriptionSet
    from .description_set_id import DescriptionSetId
    from .description_set_ref import DescriptionSetRef
    from .description_tracker_result import DescriptionTrackerResult
    from .diagnostic_severity import DiagnosticSeverity
    from .disc_facts import DiscFacts
    from .disc_item_facts import DiscItemFacts
    from .disc_report_facts import DiscReportFacts
    from .dupe_assessment import DupeAssessment
    from .dupe_assessment_id import DupeAssessmentId
    from .dupe_assessment_ref import DupeAssessmentRef
    from .dupe_decision import DupeDecision
    from .dupe_match_projection import DupeMatchProjection
    from .dupe_reason import DupeReason
    from .dupe_relation import DupeRelation
    from .dupe_search_evidence import DupeSearchEvidence
    from .encode_settings_status import EncodeSettingsStatus
    from .episode_facts import EpisodeFacts
    from .episode_title_mode import EpisodeTitleMode
    from .external_freshness import ExternalFreshness
    from .external_id_overrides import ExternalIdOverrides
    from .external_identity import ExternalIdentity
    from .external_identity_candidate import ExternalIdentityCandidate
    from .fact_provenance import FactProvenance
    from .failed_tracker_retry_ref import FailedTrackerRetryRef
    from .frame_preview import FramePreview
    from .generated_release_name_variants import GeneratedReleaseNameVariants
    from .get_release_workflow_media_plan_request import GetReleaseWorkflowMediaPlanRequest
    from .get_release_workflow_request import GetReleaseWorkflowRequest
    from .goal_availability import GoalAvailability
    from .hdr_evidence_origin import HdrEvidenceOrigin
    from .hdr_evidence_status import HdrEvidenceStatus
    from .hdr_facts import HdrFacts
    from .hdr_format import HdrFormat
    from .hosted_image_attempt import HostedImageAttempt
    from .identity_conflict_status import IdentityConflictStatus
    from .identity_dependency import IdentityDependency
    from .identity_dependency_set import IdentityDependencySet
    from .identity_override_state import IdentityOverrideState
    from .identity_provenance import IdentityProvenance
    from .identity_provenance_set import IdentityProvenanceSet
    from .identity_provider import IdentityProvider
    from .identity_resolution_key import IdentityResolutionKey
    from .image_host_overrides import ImageHostOverrides
    from .imdb_edition_detail import ImdbEditionDetail
    from .imdb_episode import ImdbEpisode
    from .imdb_metadata import ImdbMetadata
    from .imdb_person import ImdbPerson
    from .imdb_release_date import ImdbReleaseDate
    from .imdb_season_summary import ImdbSeasonSummary
    from .imdbaka import Imdbaka
    from .input_readiness_field_outcome import InputReadinessFieldOutcome
    from .input_readiness_field_status import InputReadinessFieldStatus
    from .input_readiness_snapshot import InputReadinessSnapshot
    from .input_readiness_snapshot_id import InputReadinessSnapshotId
    from .input_readiness_snapshot_ref import InputReadinessSnapshotRef
    from .interaction_mode import InteractionMode
    from .invalidate_release_workflow_trackers_request import InvalidateReleaseWorkflowTrackersRequest
    from .media_artifact import MediaArtifact
    from .media_artifact_kind import MediaArtifactKind
    from .media_artifact_set import MediaArtifactSet
    from .media_artifact_set_id import MediaArtifactSetId
    from .media_artifact_set_ref import MediaArtifactSetRef
    from .media_attachment import MediaAttachment
    from .media_capture_instructions import MediaCaptureInstructions
    from .media_capture_requirement import MediaCaptureRequirement
    from .media_disc_plan import MediaDiscPlan
    from .media_facts import MediaFacts
    from .media_plan import MediaPlan
    from .media_plan_id import MediaPlanId
    from .media_track_facts import MediaTrackFacts
    from .media_track_kind import MediaTrackKind
    from .metadata_evidence_status import MetadataEvidenceStatus
    from .metadata_overrides import MetadataOverrides
    from .naming_assessment import NamingAssessment
    from .naming_facts import NamingFacts
    from .naming_requirement import NamingRequirement
    from .naming_status import NamingStatus
    from .open_active_input_request import OpenActiveInputRequest
    from .operation import Operation
    from .operation_failure import OperationFailure
    from .operation_failure_code import OperationFailureCode
    from .operation_kind import OperationKind
    from .operation_lifecycle import OperationLifecycle
    from .operation_recovery import OperationRecovery
    from .override_state import OverrideState
    from .playlist_info import PlaylistInfo
    from .playlist_instruction import PlaylistInstruction
    from .playlist_item import PlaylistItem
    from .preparation_compatibility import PreparationCompatibility
    from .preparation_controls import PreparationControls
    from .preparation_diagnostic import PreparationDiagnostic
    from .preparation_intent import PreparationIntent
    from .preparation_policy import PreparationPolicy
    from .prepare_input import PrepareInput
    from .prepared_generation import PreparedGeneration
    from .prepared_release import PreparedRelease
    from .prepared_release_display import PreparedReleaseDisplay
    from .preview_release_workflow_frame_request import PreviewReleaseWorkflowFrameRequest
    from .provider_availability_evidence import ProviderAvailabilityEvidence
    from .provider_availability_status import ProviderAvailabilityStatus
    from .provider_display import ProviderDisplay
    from .provider_display_details import ProviderDisplayDetails
    from .provider_display_summary import ProviderDisplaySummary
    from .provider_id_set import ProviderIdSet
    from .public_resource_id import PublicResourceId
    from .readiness_status import ReadinessStatus
    from .reconcile_active_input_request import ReconcileActiveInputRequest
    from .recover_legacy_active_input_request import RecoverLegacyActiveInputRequest
    from .release_active_input_request import ReleaseActiveInputRequest
    from .release_assessments import ReleaseAssessments
    from .release_correction_patch import ReleaseCorrectionPatch
    from .release_correction_values import ReleaseCorrectionValues
    from .release_corrections_snapshot import ReleaseCorrectionsSnapshot
    from .release_fact_instruction_snapshot import ReleaseFactInstructionSnapshot
    from .release_fact_instruction_snapshot_id import ReleaseFactInstructionSnapshotId
    from .release_fact_instruction_snapshot_ref import ReleaseFactInstructionSnapshotRef
    from .release_fact_instructions import ReleaseFactInstructions
    from .release_name_component import ReleaseNameComponent
    from .release_name_document import ReleaseNameDocument
    from .release_name_overrides import ReleaseNameOverrides
    from .release_name_presentation import ReleaseNamePresentation
    from .release_name_role import ReleaseNameRole
    from .release_name_variant import ReleaseNameVariant
    from .release_ref import ReleaseRef
    from .release_snapshot import ReleaseSnapshot
    from .release_snapshot_id import ReleaseSnapshotId
    from .release_snapshot_ref import ReleaseSnapshotRef
    from .release_workflow import ReleaseWorkflow
    from .release_workflow_capabilities import ReleaseWorkflowCapabilities
    from .release_workflow_capability_features import ReleaseWorkflowCapabilityFeatures
    from .release_workflow_capability_field import ReleaseWorkflowCapabilityField
    from .release_workflow_capability_resource import ReleaseWorkflowCapabilityResource
    from .release_workflow_capability_tracker import ReleaseWorkflowCapabilityTracker
    from .release_workflow_current import ReleaseWorkflowCurrent
    from .release_workflow_duplicate_disposition import ReleaseWorkflowDuplicateDisposition
    from .release_workflow_operation_request import ReleaseWorkflowOperationRequest
    from .release_workflow_prepared_release_mode import ReleaseWorkflowPreparedReleaseMode
    from .release_workflow_upload_action_identity import ReleaseWorkflowUploadActionIdentity
    from .release_workflow_upload_approval import ReleaseWorkflowUploadApproval
    from .release_workflow_upload_client import ReleaseWorkflowUploadClient
    from .release_workflow_upload_client_search import ReleaseWorkflowUploadClientSearch
    from .release_workflow_upload_confirmation import ReleaseWorkflowUploadConfirmation
    from .release_workflow_upload_description_override import ReleaseWorkflowUploadDescriptionOverride
    from .release_workflow_upload_descriptions import ReleaseWorkflowUploadDescriptions
    from .release_workflow_upload_duplicate_review import ReleaseWorkflowUploadDuplicateReview
    from .release_workflow_upload_duplicates import ReleaseWorkflowUploadDuplicates
    from .release_workflow_upload_dvd_menus import ReleaseWorkflowUploadDvdMenus
    from .release_workflow_upload_execution import ReleaseWorkflowUploadExecution
    from .release_workflow_upload_external_i_ds import ReleaseWorkflowUploadExternalIDs
    from .release_workflow_upload_facts import ReleaseWorkflowUploadFacts
    from .release_workflow_upload_feedback import ReleaseWorkflowUploadFeedback
    from .release_workflow_upload_feedback_kind import ReleaseWorkflowUploadFeedbackKind
    from .release_workflow_upload_feedback_response import ReleaseWorkflowUploadFeedbackResponse
    from .release_workflow_upload_image_hosting import ReleaseWorkflowUploadImageHosting
    from .release_workflow_upload_media import ReleaseWorkflowUploadMedia
    from .release_workflow_upload_metadata import ReleaseWorkflowUploadMetadata
    from .release_workflow_upload_metadata_selection import ReleaseWorkflowUploadMetadataSelection
    from .release_workflow_upload_mode import ReleaseWorkflowUploadMode
    from .release_workflow_upload_numeric_id import ReleaseWorkflowUploadNumericId
    from .release_workflow_upload_playlist import ReleaseWorkflowUploadPlaylist
    from .release_workflow_upload_playlist_selection import ReleaseWorkflowUploadPlaylistSelection
    from .release_workflow_upload_policy import ReleaseWorkflowUploadPolicy
    from .release_workflow_upload_preparation import ReleaseWorkflowUploadPreparation
    from .release_workflow_upload_questionnaire import ReleaseWorkflowUploadQuestionnaire
    from .release_workflow_upload_reconciliation import ReleaseWorkflowUploadReconciliation
    from .release_workflow_upload_release_name import ReleaseWorkflowUploadReleaseName
    from .release_workflow_upload_reprepare import ReleaseWorkflowUploadReprepare
    from .release_workflow_upload_screenshots import ReleaseWorkflowUploadScreenshots
    from .release_workflow_upload_source import ReleaseWorkflowUploadSource
    from .release_workflow_upload_string_id import ReleaseWorkflowUploadStringId
    from .release_workflow_upload_tik_options import ReleaseWorkflowUploadTikOptions
    from .release_workflow_upload_torrent import ReleaseWorkflowUploadTorrent
    from .release_workflow_upload_tracker_approval import ReleaseWorkflowUploadTrackerApproval
    from .release_workflow_upload_tracker_authentication import ReleaseWorkflowUploadTrackerAuthentication
    from .release_workflow_upload_tracker_config import ReleaseWorkflowUploadTrackerConfig
    from .release_workflow_upload_tracker_input import ReleaseWorkflowUploadTrackerInput
    from .release_workflow_upload_tracker_projection import ReleaseWorkflowUploadTrackerProjection
    from .release_workflow_upload_tracker_site import ReleaseWorkflowUploadTrackerSite
    from .release_workflow_upload_trackers import ReleaseWorkflowUploadTrackers
    from .release_workflow_upload_two_factor import ReleaseWorkflowUploadTwoFactor
    from .release_workflow_upload_unattended import ReleaseWorkflowUploadUnattended
    from .remove_release_workflow_hosted_images_request import RemoveReleaseWorkflowHostedImagesRequest
    from .rendered_description import RenderedDescription
    from .reorder_release_workflow_media_request import ReorderReleaseWorkflowMediaRequest
    from .required_action import RequiredAction
    from .required_action_answer import RequiredActionAnswer
    from .required_action_id import RequiredActionId
    from .required_action_kind import RequiredActionKind
    from .required_action_option import RequiredActionOption
    from .required_action_status import RequiredActionStatus
    from .reset_release_workflow_description_override_request import ResetReleaseWorkflowDescriptionOverrideRequest
    from .retry_release_workflow_client_injection_request import RetryReleaseWorkflowClientInjectionRequest
    from .retry_release_workflow_image_host_request import RetryReleaseWorkflowImageHostRequest
    from .retry_release_workflow_upload_request import RetryReleaseWorkflowUploadRequest
    from .rule_disposition import RuleDisposition
    from .save_release_workflow_description_override_request import SaveReleaseWorkflowDescriptionOverrideRequest
    from .screenshot_purpose import ScreenshotPurpose
    from .screenshot_selection import ScreenshotSelection
    from .set_release_workflow_media_selection_request import SetReleaseWorkflowMediaSelectionRequest
    from .source_classification import SourceClassification
    from .source_entry_type import SourceEntryType
    from .source_manifest import SourceManifest
    from .source_manifest_entry import SourceManifestEntry
    from .source_scoped_metadata import SourceScopedMetadata
    from .stage_status import StageStatus
    from .stored_release_corrections_v1 import StoredReleaseCorrectionsV1
    from .submission_exclusion import SubmissionExclusion
    from .t_vmaze_metadata import TVmazeMetadata
    from .tik_overrides import TikOverrides
    from .tmdb_company import TmdbCompany
    from .tmdb_country import TmdbCountry
    from .tmdb_localized_data import TmdbLocalizedData
    from .tmdb_metadata import TmdbMetadata
    from .tmdb_network import TmdbNetwork
    from .torrent_overrides import TorrentOverrides
    from .track_language_correction import TrackLanguageCorrection
    from .tracker_approval import TrackerApproval
    from .tracker_approval_snapshot import TrackerApprovalSnapshot
    from .tracker_approval_snapshot_id import TrackerApprovalSnapshotId
    from .tracker_approval_snapshot_ref import TrackerApprovalSnapshotRef
    from .tracker_artifact_requirements import TrackerArtifactRequirements
    from .tracker_capability_descriptor import TrackerCapabilityDescriptor
    from .tracker_catalog_descriptor import TrackerCatalogDescriptor
    from .tracker_catalog_field import TrackerCatalogField
    from .tracker_catalog_snapshot import TrackerCatalogSnapshot
    from .tracker_catalog_snapshot_id import TrackerCatalogSnapshotId
    from .tracker_catalog_snapshot_ref import TrackerCatalogSnapshotRef
    from .tracker_config_overrides import TrackerConfigOverrides
    from .tracker_derived_flag import TrackerDerivedFlag
    from .tracker_dry_run_report import TrackerDryRunReport
    from .tracker_dupe_assessment import TrackerDupeAssessment
    from .tracker_duplicate_criteria import TrackerDuplicateCriteria
    from .tracker_duplicate_target import TrackerDuplicateTarget
    from .tracker_id import TrackerId
    from .tracker_lane_outcome import TrackerLaneOutcome
    from .tracker_policy_decision import TrackerPolicyDecision
    from .tracker_preflight_assessment import TrackerPreflightAssessment
    from .tracker_preflight_assessment_id import TrackerPreflightAssessmentId
    from .tracker_preflight_assessment_ref import TrackerPreflightAssessmentRef
    from .tracker_preflight_result import TrackerPreflightResult
    from .tracker_preflight_state import TrackerPreflightState
    from .tracker_preview import TrackerPreview
    from .tracker_projection_instruction_snapshot import TrackerProjectionInstructionSnapshot
    from .tracker_projection_instruction_snapshot_id import TrackerProjectionInstructionSnapshotId
    from .tracker_projection_instruction_snapshot_ref import TrackerProjectionInstructionSnapshotRef
    from .tracker_projection_instructions import TrackerProjectionInstructions
    from .tracker_provider_id import TrackerProviderId
    from .tracker_questionnaire import TrackerQuestionnaire
    from .tracker_questionnaire_field import TrackerQuestionnaireField
    from .tracker_questionnaire_requirement import TrackerQuestionnaireRequirement
    from .tracker_release_name import TrackerReleaseName
    from .tracker_release_name_role import TrackerReleaseNameRole
    from .tracker_release_projection import TrackerReleaseProjection
    from .tracker_release_projection_set import TrackerReleaseProjectionSet
    from .tracker_release_projection_set_id import TrackerReleaseProjectionSetId
    from .tracker_release_projection_set_ref import TrackerReleaseProjectionSetRef
    from .tracker_runtime_entry import TrackerRuntimeEntry
    from .tracker_runtime_snapshot import TrackerRuntimeSnapshot
    from .tracker_runtime_snapshot_id import TrackerRuntimeSnapshotId
    from .tracker_runtime_snapshot_ref import TrackerRuntimeSnapshotRef
    from .tracker_selection import TrackerSelection
    from .tracker_selection_id import TrackerSelectionId
    from .tracker_selection_ref import TrackerSelectionRef
    from .tracker_site_overrides import TrackerSiteOverrides
    from .tracker_taxonomy import TrackerTaxonomy
    from .tracker_taxonomy_value import TrackerTaxonomyValue
    from .tvdb_episode_metadata import TvdbEpisodeMetadata
    from .tvdb_metadata import TvdbMetadata
    from .tvdb_name_disambiguation import TvdbNameDisambiguation
    from .unique_id_status import UniqueIdStatus
    from .upload_approval import UploadApproval
    from .upload_dry_run_result import UploadDryRunResult
    from .upload_dry_run_result_id import UploadDryRunResultId
    from .upload_dry_run_result_ref import UploadDryRunResultRef
    from .upload_eligibility import UploadEligibility
    from .upload_options import UploadOptions
    from .upload_plan_field import UploadPlanField
    from .upload_plan_file import UploadPlanFile
    from .upload_release_workflow_images_request import UploadReleaseWorkflowImagesRequest
    from .upload_result import UploadResult
    from .upload_result_id import UploadResultId
    from .upload_result_ref import UploadResultRef
    from .upload_skip_reason import UploadSkipReason
    from .upload_tracker_result import UploadTrackerResult
    from .video_bitrate_assessment import VideoBitrateAssessment
    from .video_bitrate_status import VideoBitrateStatus
    from .workflow_authority import WorkflowAuthority
    from .workflow_continuation import WorkflowContinuation
    from .workflow_disposition import WorkflowDisposition
    from .workflow_event import WorkflowEvent
    from .workflow_event_scope import WorkflowEventScope
    from .workflow_event_severity import WorkflowEventSeverity
    from .workflow_exact_refs import WorkflowExactRefs
    from .workflow_execution_mode import WorkflowExecutionMode
    from .workflow_external_effect_kind import WorkflowExternalEffectKind
    from .workflow_failure import WorkflowFailure
    from .workflow_fingerprint import WorkflowFingerprint
    from .workflow_goal import WorkflowGoal
    from .workflow_id import WorkflowId
    from .workflow_intent import WorkflowIntent
    from .workflow_media_selection import WorkflowMediaSelection
    from .workflow_operation_id import WorkflowOperationId
    from .workflow_operation_item import WorkflowOperationItem
    from .workflow_operation_result import WorkflowOperationResult
    from .workflow_operation_result_kind import WorkflowOperationResultKind
    from .workflow_patchstring import WorkflowPatchstring
    from .workflow_resource_id import WorkflowResourceId
    from .workflow_resource_ref import WorkflowResourceRef
    from .workflow_revision import WorkflowRevision
    from .workflow_status import WorkflowStatus
_dynamic_imports: typing.Dict[str, str] = {
    "ActiveInputSnapshot": ".active_input_snapshot",
    "ActiveInputState": ".active_input_state",
    "AniListAiringEpisode": ".ani_list_airing_episode",
    "AniListExternalLink": ".ani_list_external_link",
    "AniListMetadata": ".ani_list_metadata",
    "AniListStudio": ".ani_list_studio",
    "AniListTag": ".ani_list_tag",
    "AniListTrailer": ".ani_list_trailer",
    "ApiErrorResponse": ".api_error_response",
    "AttachReleaseWorkflowMediaRequest": ".attach_release_workflow_media_request",
    "BlurayDiscSpec": ".bluray_disc_spec",
    "BlurayImage": ".bluray_image",
    "BlurayMetadata": ".bluray_metadata",
    "BlurayPlaybackSpec": ".bluray_playback_spec",
    "BlurayReleaseCandidate": ".bluray_release_candidate",
    "BluraySpecs": ".bluray_specs",
    "BlurayVideoSpec": ".bluray_video_spec",
    "CancelReleaseWorkflowRequest": ".cancel_release_workflow_request",
    "CanonicalCategory": ".canonical_category",
    "ClientInjectionOutcome": ".client_injection_outcome",
    "ClientInjectionRetryRef": ".client_injection_retry_ref",
    "ClientOverrides": ".client_overrides",
    "ClientSearchPolicy": ".client_search_policy",
    "ContentBinding": ".content_binding",
    "ContinueReleaseWorkflowRequest": ".continue_release_workflow_request",
    "CorrectionConfirmation": ".correction_confirmation",
    "CorrectionField": ".correction_field",
    "CorrectionFieldRef": ".correction_field_ref",
    "CreateReleaseWorkflowUploadRequest": ".create_release_workflow_upload_request",
    "DeleteReleaseWorkflowMediaRequest": ".delete_release_workflow_media_request",
    "DescriptionInstructions": ".description_instructions",
    "DescriptionOverrideInput": ".description_override_input",
    "DescriptionOverrideMutation": ".description_override_mutation",
    "DescriptionSet": ".description_set",
    "DescriptionSetId": ".description_set_id",
    "DescriptionSetRef": ".description_set_ref",
    "DescriptionTrackerResult": ".description_tracker_result",
    "DiagnosticSeverity": ".diagnostic_severity",
    "DiscFacts": ".disc_facts",
    "DiscItemFacts": ".disc_item_facts",
    "DiscReportFacts": ".disc_report_facts",
    "DupeAssessment": ".dupe_assessment",
    "DupeAssessmentId": ".dupe_assessment_id",
    "DupeAssessmentRef": ".dupe_assessment_ref",
    "DupeDecision": ".dupe_decision",
    "DupeMatchProjection": ".dupe_match_projection",
    "DupeReason": ".dupe_reason",
    "DupeRelation": ".dupe_relation",
    "DupeSearchEvidence": ".dupe_search_evidence",
    "EncodeSettingsStatus": ".encode_settings_status",
    "EpisodeFacts": ".episode_facts",
    "EpisodeTitleMode": ".episode_title_mode",
    "ExternalFreshness": ".external_freshness",
    "ExternalIdOverrides": ".external_id_overrides",
    "ExternalIdentity": ".external_identity",
    "ExternalIdentityCandidate": ".external_identity_candidate",
    "FactProvenance": ".fact_provenance",
    "FailedTrackerRetryRef": ".failed_tracker_retry_ref",
    "FramePreview": ".frame_preview",
    "GeneratedReleaseNameVariants": ".generated_release_name_variants",
    "GetReleaseWorkflowMediaPlanRequest": ".get_release_workflow_media_plan_request",
    "GetReleaseWorkflowRequest": ".get_release_workflow_request",
    "GoalAvailability": ".goal_availability",
    "HdrEvidenceOrigin": ".hdr_evidence_origin",
    "HdrEvidenceStatus": ".hdr_evidence_status",
    "HdrFacts": ".hdr_facts",
    "HdrFormat": ".hdr_format",
    "HostedImageAttempt": ".hosted_image_attempt",
    "IdentityConflictStatus": ".identity_conflict_status",
    "IdentityDependency": ".identity_dependency",
    "IdentityDependencySet": ".identity_dependency_set",
    "IdentityOverrideState": ".identity_override_state",
    "IdentityProvenance": ".identity_provenance",
    "IdentityProvenanceSet": ".identity_provenance_set",
    "IdentityProvider": ".identity_provider",
    "IdentityResolutionKey": ".identity_resolution_key",
    "ImageHostOverrides": ".image_host_overrides",
    "ImdbEditionDetail": ".imdb_edition_detail",
    "ImdbEpisode": ".imdb_episode",
    "ImdbMetadata": ".imdb_metadata",
    "ImdbPerson": ".imdb_person",
    "ImdbReleaseDate": ".imdb_release_date",
    "ImdbSeasonSummary": ".imdb_season_summary",
    "Imdbaka": ".imdbaka",
    "InputReadinessFieldOutcome": ".input_readiness_field_outcome",
    "InputReadinessFieldStatus": ".input_readiness_field_status",
    "InputReadinessSnapshot": ".input_readiness_snapshot",
    "InputReadinessSnapshotId": ".input_readiness_snapshot_id",
    "InputReadinessSnapshotRef": ".input_readiness_snapshot_ref",
    "InteractionMode": ".interaction_mode",
    "InvalidateReleaseWorkflowTrackersRequest": ".invalidate_release_workflow_trackers_request",
    "MediaArtifact": ".media_artifact",
    "MediaArtifactKind": ".media_artifact_kind",
    "MediaArtifactSet": ".media_artifact_set",
    "MediaArtifactSetId": ".media_artifact_set_id",
    "MediaArtifactSetRef": ".media_artifact_set_ref",
    "MediaAttachment": ".media_attachment",
    "MediaCaptureInstructions": ".media_capture_instructions",
    "MediaCaptureRequirement": ".media_capture_requirement",
    "MediaDiscPlan": ".media_disc_plan",
    "MediaFacts": ".media_facts",
    "MediaPlan": ".media_plan",
    "MediaPlanId": ".media_plan_id",
    "MediaTrackFacts": ".media_track_facts",
    "MediaTrackKind": ".media_track_kind",
    "MetadataEvidenceStatus": ".metadata_evidence_status",
    "MetadataOverrides": ".metadata_overrides",
    "NamingAssessment": ".naming_assessment",
    "NamingFacts": ".naming_facts",
    "NamingRequirement": ".naming_requirement",
    "NamingStatus": ".naming_status",
    "OpenActiveInputRequest": ".open_active_input_request",
    "Operation": ".operation",
    "OperationFailure": ".operation_failure",
    "OperationFailureCode": ".operation_failure_code",
    "OperationKind": ".operation_kind",
    "OperationLifecycle": ".operation_lifecycle",
    "OperationRecovery": ".operation_recovery",
    "OverrideState": ".override_state",
    "PlaylistInfo": ".playlist_info",
    "PlaylistInstruction": ".playlist_instruction",
    "PlaylistItem": ".playlist_item",
    "PreparationCompatibility": ".preparation_compatibility",
    "PreparationControls": ".preparation_controls",
    "PreparationDiagnostic": ".preparation_diagnostic",
    "PreparationIntent": ".preparation_intent",
    "PreparationPolicy": ".preparation_policy",
    "PrepareInput": ".prepare_input",
    "PreparedGeneration": ".prepared_generation",
    "PreparedRelease": ".prepared_release",
    "PreparedReleaseDisplay": ".prepared_release_display",
    "PreviewReleaseWorkflowFrameRequest": ".preview_release_workflow_frame_request",
    "ProviderAvailabilityEvidence": ".provider_availability_evidence",
    "ProviderAvailabilityStatus": ".provider_availability_status",
    "ProviderDisplay": ".provider_display",
    "ProviderDisplayDetails": ".provider_display_details",
    "ProviderDisplaySummary": ".provider_display_summary",
    "ProviderIdSet": ".provider_id_set",
    "PublicResourceId": ".public_resource_id",
    "ReadinessStatus": ".readiness_status",
    "ReconcileActiveInputRequest": ".reconcile_active_input_request",
    "RecoverLegacyActiveInputRequest": ".recover_legacy_active_input_request",
    "ReleaseActiveInputRequest": ".release_active_input_request",
    "ReleaseAssessments": ".release_assessments",
    "ReleaseCorrectionPatch": ".release_correction_patch",
    "ReleaseCorrectionValues": ".release_correction_values",
    "ReleaseCorrectionsSnapshot": ".release_corrections_snapshot",
    "ReleaseFactInstructionSnapshot": ".release_fact_instruction_snapshot",
    "ReleaseFactInstructionSnapshotId": ".release_fact_instruction_snapshot_id",
    "ReleaseFactInstructionSnapshotRef": ".release_fact_instruction_snapshot_ref",
    "ReleaseFactInstructions": ".release_fact_instructions",
    "ReleaseNameComponent": ".release_name_component",
    "ReleaseNameDocument": ".release_name_document",
    "ReleaseNameOverrides": ".release_name_overrides",
    "ReleaseNamePresentation": ".release_name_presentation",
    "ReleaseNameRole": ".release_name_role",
    "ReleaseNameVariant": ".release_name_variant",
    "ReleaseRef": ".release_ref",
    "ReleaseSnapshot": ".release_snapshot",
    "ReleaseSnapshotId": ".release_snapshot_id",
    "ReleaseSnapshotRef": ".release_snapshot_ref",
    "ReleaseWorkflow": ".release_workflow",
    "ReleaseWorkflowCapabilities": ".release_workflow_capabilities",
    "ReleaseWorkflowCapabilityFeatures": ".release_workflow_capability_features",
    "ReleaseWorkflowCapabilityField": ".release_workflow_capability_field",
    "ReleaseWorkflowCapabilityResource": ".release_workflow_capability_resource",
    "ReleaseWorkflowCapabilityTracker": ".release_workflow_capability_tracker",
    "ReleaseWorkflowCurrent": ".release_workflow_current",
    "ReleaseWorkflowDuplicateDisposition": ".release_workflow_duplicate_disposition",
    "ReleaseWorkflowOperationRequest": ".release_workflow_operation_request",
    "ReleaseWorkflowPreparedReleaseMode": ".release_workflow_prepared_release_mode",
    "ReleaseWorkflowUploadActionIdentity": ".release_workflow_upload_action_identity",
    "ReleaseWorkflowUploadApproval": ".release_workflow_upload_approval",
    "ReleaseWorkflowUploadClient": ".release_workflow_upload_client",
    "ReleaseWorkflowUploadClientSearch": ".release_workflow_upload_client_search",
    "ReleaseWorkflowUploadConfirmation": ".release_workflow_upload_confirmation",
    "ReleaseWorkflowUploadDescriptionOverride": ".release_workflow_upload_description_override",
    "ReleaseWorkflowUploadDescriptions": ".release_workflow_upload_descriptions",
    "ReleaseWorkflowUploadDuplicateReview": ".release_workflow_upload_duplicate_review",
    "ReleaseWorkflowUploadDuplicates": ".release_workflow_upload_duplicates",
    "ReleaseWorkflowUploadDvdMenus": ".release_workflow_upload_dvd_menus",
    "ReleaseWorkflowUploadExecution": ".release_workflow_upload_execution",
    "ReleaseWorkflowUploadExternalIDs": ".release_workflow_upload_external_i_ds",
    "ReleaseWorkflowUploadFacts": ".release_workflow_upload_facts",
    "ReleaseWorkflowUploadFeedback": ".release_workflow_upload_feedback",
    "ReleaseWorkflowUploadFeedbackKind": ".release_workflow_upload_feedback_kind",
    "ReleaseWorkflowUploadFeedbackResponse": ".release_workflow_upload_feedback_response",
    "ReleaseWorkflowUploadImageHosting": ".release_workflow_upload_image_hosting",
    "ReleaseWorkflowUploadMedia": ".release_workflow_upload_media",
    "ReleaseWorkflowUploadMetadata": ".release_workflow_upload_metadata",
    "ReleaseWorkflowUploadMetadataSelection": ".release_workflow_upload_metadata_selection",
    "ReleaseWorkflowUploadMode": ".release_workflow_upload_mode",
    "ReleaseWorkflowUploadNumericId": ".release_workflow_upload_numeric_id",
    "ReleaseWorkflowUploadPlaylist": ".release_workflow_upload_playlist",
    "ReleaseWorkflowUploadPlaylistSelection": ".release_workflow_upload_playlist_selection",
    "ReleaseWorkflowUploadPolicy": ".release_workflow_upload_policy",
    "ReleaseWorkflowUploadPreparation": ".release_workflow_upload_preparation",
    "ReleaseWorkflowUploadQuestionnaire": ".release_workflow_upload_questionnaire",
    "ReleaseWorkflowUploadReconciliation": ".release_workflow_upload_reconciliation",
    "ReleaseWorkflowUploadReleaseName": ".release_workflow_upload_release_name",
    "ReleaseWorkflowUploadReprepare": ".release_workflow_upload_reprepare",
    "ReleaseWorkflowUploadScreenshots": ".release_workflow_upload_screenshots",
    "ReleaseWorkflowUploadSource": ".release_workflow_upload_source",
    "ReleaseWorkflowUploadStringId": ".release_workflow_upload_string_id",
    "ReleaseWorkflowUploadTikOptions": ".release_workflow_upload_tik_options",
    "ReleaseWorkflowUploadTorrent": ".release_workflow_upload_torrent",
    "ReleaseWorkflowUploadTrackerApproval": ".release_workflow_upload_tracker_approval",
    "ReleaseWorkflowUploadTrackerAuthentication": ".release_workflow_upload_tracker_authentication",
    "ReleaseWorkflowUploadTrackerConfig": ".release_workflow_upload_tracker_config",
    "ReleaseWorkflowUploadTrackerInput": ".release_workflow_upload_tracker_input",
    "ReleaseWorkflowUploadTrackerProjection": ".release_workflow_upload_tracker_projection",
    "ReleaseWorkflowUploadTrackerSite": ".release_workflow_upload_tracker_site",
    "ReleaseWorkflowUploadTrackers": ".release_workflow_upload_trackers",
    "ReleaseWorkflowUploadTwoFactor": ".release_workflow_upload_two_factor",
    "ReleaseWorkflowUploadUnattended": ".release_workflow_upload_unattended",
    "RemoveReleaseWorkflowHostedImagesRequest": ".remove_release_workflow_hosted_images_request",
    "RenderedDescription": ".rendered_description",
    "ReorderReleaseWorkflowMediaRequest": ".reorder_release_workflow_media_request",
    "RequiredAction": ".required_action",
    "RequiredActionAnswer": ".required_action_answer",
    "RequiredActionId": ".required_action_id",
    "RequiredActionKind": ".required_action_kind",
    "RequiredActionOption": ".required_action_option",
    "RequiredActionStatus": ".required_action_status",
    "ResetReleaseWorkflowDescriptionOverrideRequest": ".reset_release_workflow_description_override_request",
    "RetryReleaseWorkflowClientInjectionRequest": ".retry_release_workflow_client_injection_request",
    "RetryReleaseWorkflowImageHostRequest": ".retry_release_workflow_image_host_request",
    "RetryReleaseWorkflowUploadRequest": ".retry_release_workflow_upload_request",
    "RuleDisposition": ".rule_disposition",
    "SaveReleaseWorkflowDescriptionOverrideRequest": ".save_release_workflow_description_override_request",
    "ScreenshotPurpose": ".screenshot_purpose",
    "ScreenshotSelection": ".screenshot_selection",
    "SetReleaseWorkflowMediaSelectionRequest": ".set_release_workflow_media_selection_request",
    "SourceClassification": ".source_classification",
    "SourceEntryType": ".source_entry_type",
    "SourceManifest": ".source_manifest",
    "SourceManifestEntry": ".source_manifest_entry",
    "SourceScopedMetadata": ".source_scoped_metadata",
    "StageStatus": ".stage_status",
    "StoredReleaseCorrectionsV1": ".stored_release_corrections_v1",
    "SubmissionExclusion": ".submission_exclusion",
    "TVmazeMetadata": ".t_vmaze_metadata",
    "TikOverrides": ".tik_overrides",
    "TmdbCompany": ".tmdb_company",
    "TmdbCountry": ".tmdb_country",
    "TmdbLocalizedData": ".tmdb_localized_data",
    "TmdbMetadata": ".tmdb_metadata",
    "TmdbNetwork": ".tmdb_network",
    "TorrentOverrides": ".torrent_overrides",
    "TrackLanguageCorrection": ".track_language_correction",
    "TrackerApproval": ".tracker_approval",
    "TrackerApprovalSnapshot": ".tracker_approval_snapshot",
    "TrackerApprovalSnapshotId": ".tracker_approval_snapshot_id",
    "TrackerApprovalSnapshotRef": ".tracker_approval_snapshot_ref",
    "TrackerArtifactRequirements": ".tracker_artifact_requirements",
    "TrackerCapabilityDescriptor": ".tracker_capability_descriptor",
    "TrackerCatalogDescriptor": ".tracker_catalog_descriptor",
    "TrackerCatalogField": ".tracker_catalog_field",
    "TrackerCatalogSnapshot": ".tracker_catalog_snapshot",
    "TrackerCatalogSnapshotId": ".tracker_catalog_snapshot_id",
    "TrackerCatalogSnapshotRef": ".tracker_catalog_snapshot_ref",
    "TrackerConfigOverrides": ".tracker_config_overrides",
    "TrackerDerivedFlag": ".tracker_derived_flag",
    "TrackerDryRunReport": ".tracker_dry_run_report",
    "TrackerDupeAssessment": ".tracker_dupe_assessment",
    "TrackerDuplicateCriteria": ".tracker_duplicate_criteria",
    "TrackerDuplicateTarget": ".tracker_duplicate_target",
    "TrackerId": ".tracker_id",
    "TrackerLaneOutcome": ".tracker_lane_outcome",
    "TrackerPolicyDecision": ".tracker_policy_decision",
    "TrackerPreflightAssessment": ".tracker_preflight_assessment",
    "TrackerPreflightAssessmentId": ".tracker_preflight_assessment_id",
    "TrackerPreflightAssessmentRef": ".tracker_preflight_assessment_ref",
    "TrackerPreflightResult": ".tracker_preflight_result",
    "TrackerPreflightState": ".tracker_preflight_state",
    "TrackerPreview": ".tracker_preview",
    "TrackerProjectionInstructionSnapshot": ".tracker_projection_instruction_snapshot",
    "TrackerProjectionInstructionSnapshotId": ".tracker_projection_instruction_snapshot_id",
    "TrackerProjectionInstructionSnapshotRef": ".tracker_projection_instruction_snapshot_ref",
    "TrackerProjectionInstructions": ".tracker_projection_instructions",
    "TrackerProviderId": ".tracker_provider_id",
    "TrackerQuestionnaire": ".tracker_questionnaire",
    "TrackerQuestionnaireField": ".tracker_questionnaire_field",
    "TrackerQuestionnaireRequirement": ".tracker_questionnaire_requirement",
    "TrackerReleaseName": ".tracker_release_name",
    "TrackerReleaseNameRole": ".tracker_release_name_role",
    "TrackerReleaseProjection": ".tracker_release_projection",
    "TrackerReleaseProjectionSet": ".tracker_release_projection_set",
    "TrackerReleaseProjectionSetId": ".tracker_release_projection_set_id",
    "TrackerReleaseProjectionSetRef": ".tracker_release_projection_set_ref",
    "TrackerRuntimeEntry": ".tracker_runtime_entry",
    "TrackerRuntimeSnapshot": ".tracker_runtime_snapshot",
    "TrackerRuntimeSnapshotId": ".tracker_runtime_snapshot_id",
    "TrackerRuntimeSnapshotRef": ".tracker_runtime_snapshot_ref",
    "TrackerSelection": ".tracker_selection",
    "TrackerSelectionId": ".tracker_selection_id",
    "TrackerSelectionRef": ".tracker_selection_ref",
    "TrackerSiteOverrides": ".tracker_site_overrides",
    "TrackerTaxonomy": ".tracker_taxonomy",
    "TrackerTaxonomyValue": ".tracker_taxonomy_value",
    "TvdbEpisodeMetadata": ".tvdb_episode_metadata",
    "TvdbMetadata": ".tvdb_metadata",
    "TvdbNameDisambiguation": ".tvdb_name_disambiguation",
    "UniqueIdStatus": ".unique_id_status",
    "UploadApproval": ".upload_approval",
    "UploadDryRunResult": ".upload_dry_run_result",
    "UploadDryRunResultId": ".upload_dry_run_result_id",
    "UploadDryRunResultRef": ".upload_dry_run_result_ref",
    "UploadEligibility": ".upload_eligibility",
    "UploadOptions": ".upload_options",
    "UploadPlanField": ".upload_plan_field",
    "UploadPlanFile": ".upload_plan_file",
    "UploadReleaseWorkflowImagesRequest": ".upload_release_workflow_images_request",
    "UploadResult": ".upload_result",
    "UploadResultId": ".upload_result_id",
    "UploadResultRef": ".upload_result_ref",
    "UploadSkipReason": ".upload_skip_reason",
    "UploadTrackerResult": ".upload_tracker_result",
    "VideoBitrateAssessment": ".video_bitrate_assessment",
    "VideoBitrateStatus": ".video_bitrate_status",
    "WorkflowAuthority": ".workflow_authority",
    "WorkflowContinuation": ".workflow_continuation",
    "WorkflowDisposition": ".workflow_disposition",
    "WorkflowEvent": ".workflow_event",
    "WorkflowEventScope": ".workflow_event_scope",
    "WorkflowEventSeverity": ".workflow_event_severity",
    "WorkflowExactRefs": ".workflow_exact_refs",
    "WorkflowExecutionMode": ".workflow_execution_mode",
    "WorkflowExternalEffectKind": ".workflow_external_effect_kind",
    "WorkflowFailure": ".workflow_failure",
    "WorkflowFingerprint": ".workflow_fingerprint",
    "WorkflowGoal": ".workflow_goal",
    "WorkflowId": ".workflow_id",
    "WorkflowIntent": ".workflow_intent",
    "WorkflowMediaSelection": ".workflow_media_selection",
    "WorkflowOperationId": ".workflow_operation_id",
    "WorkflowOperationItem": ".workflow_operation_item",
    "WorkflowOperationResult": ".workflow_operation_result",
    "WorkflowOperationResultKind": ".workflow_operation_result_kind",
    "WorkflowPatchstring": ".workflow_patchstring",
    "WorkflowResourceId": ".workflow_resource_id",
    "WorkflowResourceRef": ".workflow_resource_ref",
    "WorkflowRevision": ".workflow_revision",
    "WorkflowStatus": ".workflow_status",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "ActiveInputSnapshot",
    "ActiveInputState",
    "AniListAiringEpisode",
    "AniListExternalLink",
    "AniListMetadata",
    "AniListStudio",
    "AniListTag",
    "AniListTrailer",
    "ApiErrorResponse",
    "AttachReleaseWorkflowMediaRequest",
    "BlurayDiscSpec",
    "BlurayImage",
    "BlurayMetadata",
    "BlurayPlaybackSpec",
    "BlurayReleaseCandidate",
    "BluraySpecs",
    "BlurayVideoSpec",
    "CancelReleaseWorkflowRequest",
    "CanonicalCategory",
    "ClientInjectionOutcome",
    "ClientInjectionRetryRef",
    "ClientOverrides",
    "ClientSearchPolicy",
    "ContentBinding",
    "ContinueReleaseWorkflowRequest",
    "CorrectionConfirmation",
    "CorrectionField",
    "CorrectionFieldRef",
    "CreateReleaseWorkflowUploadRequest",
    "DeleteReleaseWorkflowMediaRequest",
    "DescriptionInstructions",
    "DescriptionOverrideInput",
    "DescriptionOverrideMutation",
    "DescriptionSet",
    "DescriptionSetId",
    "DescriptionSetRef",
    "DescriptionTrackerResult",
    "DiagnosticSeverity",
    "DiscFacts",
    "DiscItemFacts",
    "DiscReportFacts",
    "DupeAssessment",
    "DupeAssessmentId",
    "DupeAssessmentRef",
    "DupeDecision",
    "DupeMatchProjection",
    "DupeReason",
    "DupeRelation",
    "DupeSearchEvidence",
    "EncodeSettingsStatus",
    "EpisodeFacts",
    "EpisodeTitleMode",
    "ExternalFreshness",
    "ExternalIdOverrides",
    "ExternalIdentity",
    "ExternalIdentityCandidate",
    "FactProvenance",
    "FailedTrackerRetryRef",
    "FramePreview",
    "GeneratedReleaseNameVariants",
    "GetReleaseWorkflowMediaPlanRequest",
    "GetReleaseWorkflowRequest",
    "GoalAvailability",
    "HdrEvidenceOrigin",
    "HdrEvidenceStatus",
    "HdrFacts",
    "HdrFormat",
    "HostedImageAttempt",
    "IdentityConflictStatus",
    "IdentityDependency",
    "IdentityDependencySet",
    "IdentityOverrideState",
    "IdentityProvenance",
    "IdentityProvenanceSet",
    "IdentityProvider",
    "IdentityResolutionKey",
    "ImageHostOverrides",
    "ImdbEditionDetail",
    "ImdbEpisode",
    "ImdbMetadata",
    "ImdbPerson",
    "ImdbReleaseDate",
    "ImdbSeasonSummary",
    "Imdbaka",
    "InputReadinessFieldOutcome",
    "InputReadinessFieldStatus",
    "InputReadinessSnapshot",
    "InputReadinessSnapshotId",
    "InputReadinessSnapshotRef",
    "InteractionMode",
    "InvalidateReleaseWorkflowTrackersRequest",
    "MediaArtifact",
    "MediaArtifactKind",
    "MediaArtifactSet",
    "MediaArtifactSetId",
    "MediaArtifactSetRef",
    "MediaAttachment",
    "MediaCaptureInstructions",
    "MediaCaptureRequirement",
    "MediaDiscPlan",
    "MediaFacts",
    "MediaPlan",
    "MediaPlanId",
    "MediaTrackFacts",
    "MediaTrackKind",
    "MetadataEvidenceStatus",
    "MetadataOverrides",
    "NamingAssessment",
    "NamingFacts",
    "NamingRequirement",
    "NamingStatus",
    "OpenActiveInputRequest",
    "Operation",
    "OperationFailure",
    "OperationFailureCode",
    "OperationKind",
    "OperationLifecycle",
    "OperationRecovery",
    "OverrideState",
    "PlaylistInfo",
    "PlaylistInstruction",
    "PlaylistItem",
    "PreparationCompatibility",
    "PreparationControls",
    "PreparationDiagnostic",
    "PreparationIntent",
    "PreparationPolicy",
    "PrepareInput",
    "PreparedGeneration",
    "PreparedRelease",
    "PreparedReleaseDisplay",
    "PreviewReleaseWorkflowFrameRequest",
    "ProviderAvailabilityEvidence",
    "ProviderAvailabilityStatus",
    "ProviderDisplay",
    "ProviderDisplayDetails",
    "ProviderDisplaySummary",
    "ProviderIdSet",
    "PublicResourceId",
    "ReadinessStatus",
    "ReconcileActiveInputRequest",
    "RecoverLegacyActiveInputRequest",
    "ReleaseActiveInputRequest",
    "ReleaseAssessments",
    "ReleaseCorrectionPatch",
    "ReleaseCorrectionValues",
    "ReleaseCorrectionsSnapshot",
    "ReleaseFactInstructionSnapshot",
    "ReleaseFactInstructionSnapshotId",
    "ReleaseFactInstructionSnapshotRef",
    "ReleaseFactInstructions",
    "ReleaseNameComponent",
    "ReleaseNameDocument",
    "ReleaseNameOverrides",
    "ReleaseNamePresentation",
    "ReleaseNameRole",
    "ReleaseNameVariant",
    "ReleaseRef",
    "ReleaseSnapshot",
    "ReleaseSnapshotId",
    "ReleaseSnapshotRef",
    "ReleaseWorkflow",
    "ReleaseWorkflowCapabilities",
    "ReleaseWorkflowCapabilityFeatures",
    "ReleaseWorkflowCapabilityField",
    "ReleaseWorkflowCapabilityResource",
    "ReleaseWorkflowCapabilityTracker",
    "ReleaseWorkflowCurrent",
    "ReleaseWorkflowDuplicateDisposition",
    "ReleaseWorkflowOperationRequest",
    "ReleaseWorkflowPreparedReleaseMode",
    "ReleaseWorkflowUploadActionIdentity",
    "ReleaseWorkflowUploadApproval",
    "ReleaseWorkflowUploadClient",
    "ReleaseWorkflowUploadClientSearch",
    "ReleaseWorkflowUploadConfirmation",
    "ReleaseWorkflowUploadDescriptionOverride",
    "ReleaseWorkflowUploadDescriptions",
    "ReleaseWorkflowUploadDuplicateReview",
    "ReleaseWorkflowUploadDuplicates",
    "ReleaseWorkflowUploadDvdMenus",
    "ReleaseWorkflowUploadExecution",
    "ReleaseWorkflowUploadExternalIDs",
    "ReleaseWorkflowUploadFacts",
    "ReleaseWorkflowUploadFeedback",
    "ReleaseWorkflowUploadFeedbackKind",
    "ReleaseWorkflowUploadFeedbackResponse",
    "ReleaseWorkflowUploadImageHosting",
    "ReleaseWorkflowUploadMedia",
    "ReleaseWorkflowUploadMetadata",
    "ReleaseWorkflowUploadMetadataSelection",
    "ReleaseWorkflowUploadMode",
    "ReleaseWorkflowUploadNumericId",
    "ReleaseWorkflowUploadPlaylist",
    "ReleaseWorkflowUploadPlaylistSelection",
    "ReleaseWorkflowUploadPolicy",
    "ReleaseWorkflowUploadPreparation",
    "ReleaseWorkflowUploadQuestionnaire",
    "ReleaseWorkflowUploadReconciliation",
    "ReleaseWorkflowUploadReleaseName",
    "ReleaseWorkflowUploadReprepare",
    "ReleaseWorkflowUploadScreenshots",
    "ReleaseWorkflowUploadSource",
    "ReleaseWorkflowUploadStringId",
    "ReleaseWorkflowUploadTikOptions",
    "ReleaseWorkflowUploadTorrent",
    "ReleaseWorkflowUploadTrackerApproval",
    "ReleaseWorkflowUploadTrackerAuthentication",
    "ReleaseWorkflowUploadTrackerConfig",
    "ReleaseWorkflowUploadTrackerInput",
    "ReleaseWorkflowUploadTrackerProjection",
    "ReleaseWorkflowUploadTrackerSite",
    "ReleaseWorkflowUploadTrackers",
    "ReleaseWorkflowUploadTwoFactor",
    "ReleaseWorkflowUploadUnattended",
    "RemoveReleaseWorkflowHostedImagesRequest",
    "RenderedDescription",
    "ReorderReleaseWorkflowMediaRequest",
    "RequiredAction",
    "RequiredActionAnswer",
    "RequiredActionId",
    "RequiredActionKind",
    "RequiredActionOption",
    "RequiredActionStatus",
    "ResetReleaseWorkflowDescriptionOverrideRequest",
    "RetryReleaseWorkflowClientInjectionRequest",
    "RetryReleaseWorkflowImageHostRequest",
    "RetryReleaseWorkflowUploadRequest",
    "RuleDisposition",
    "SaveReleaseWorkflowDescriptionOverrideRequest",
    "ScreenshotPurpose",
    "ScreenshotSelection",
    "SetReleaseWorkflowMediaSelectionRequest",
    "SourceClassification",
    "SourceEntryType",
    "SourceManifest",
    "SourceManifestEntry",
    "SourceScopedMetadata",
    "StageStatus",
    "StoredReleaseCorrectionsV1",
    "SubmissionExclusion",
    "TVmazeMetadata",
    "TikOverrides",
    "TmdbCompany",
    "TmdbCountry",
    "TmdbLocalizedData",
    "TmdbMetadata",
    "TmdbNetwork",
    "TorrentOverrides",
    "TrackLanguageCorrection",
    "TrackerApproval",
    "TrackerApprovalSnapshot",
    "TrackerApprovalSnapshotId",
    "TrackerApprovalSnapshotRef",
    "TrackerArtifactRequirements",
    "TrackerCapabilityDescriptor",
    "TrackerCatalogDescriptor",
    "TrackerCatalogField",
    "TrackerCatalogSnapshot",
    "TrackerCatalogSnapshotId",
    "TrackerCatalogSnapshotRef",
    "TrackerConfigOverrides",
    "TrackerDerivedFlag",
    "TrackerDryRunReport",
    "TrackerDupeAssessment",
    "TrackerDuplicateCriteria",
    "TrackerDuplicateTarget",
    "TrackerId",
    "TrackerLaneOutcome",
    "TrackerPolicyDecision",
    "TrackerPreflightAssessment",
    "TrackerPreflightAssessmentId",
    "TrackerPreflightAssessmentRef",
    "TrackerPreflightResult",
    "TrackerPreflightState",
    "TrackerPreview",
    "TrackerProjectionInstructionSnapshot",
    "TrackerProjectionInstructionSnapshotId",
    "TrackerProjectionInstructionSnapshotRef",
    "TrackerProjectionInstructions",
    "TrackerProviderId",
    "TrackerQuestionnaire",
    "TrackerQuestionnaireField",
    "TrackerQuestionnaireRequirement",
    "TrackerReleaseName",
    "TrackerReleaseNameRole",
    "TrackerReleaseProjection",
    "TrackerReleaseProjectionSet",
    "TrackerReleaseProjectionSetId",
    "TrackerReleaseProjectionSetRef",
    "TrackerRuntimeEntry",
    "TrackerRuntimeSnapshot",
    "TrackerRuntimeSnapshotId",
    "TrackerRuntimeSnapshotRef",
    "TrackerSelection",
    "TrackerSelectionId",
    "TrackerSelectionRef",
    "TrackerSiteOverrides",
    "TrackerTaxonomy",
    "TrackerTaxonomyValue",
    "TvdbEpisodeMetadata",
    "TvdbMetadata",
    "TvdbNameDisambiguation",
    "UniqueIdStatus",
    "UploadApproval",
    "UploadDryRunResult",
    "UploadDryRunResultId",
    "UploadDryRunResultRef",
    "UploadEligibility",
    "UploadOptions",
    "UploadPlanField",
    "UploadPlanFile",
    "UploadReleaseWorkflowImagesRequest",
    "UploadResult",
    "UploadResultId",
    "UploadResultRef",
    "UploadSkipReason",
    "UploadTrackerResult",
    "VideoBitrateAssessment",
    "VideoBitrateStatus",
    "WorkflowAuthority",
    "WorkflowContinuation",
    "WorkflowDisposition",
    "WorkflowEvent",
    "WorkflowEventScope",
    "WorkflowEventSeverity",
    "WorkflowExactRefs",
    "WorkflowExecutionMode",
    "WorkflowExternalEffectKind",
    "WorkflowFailure",
    "WorkflowFingerprint",
    "WorkflowGoal",
    "WorkflowId",
    "WorkflowIntent",
    "WorkflowMediaSelection",
    "WorkflowOperationId",
    "WorkflowOperationItem",
    "WorkflowOperationResult",
    "WorkflowOperationResultKind",
    "WorkflowPatchstring",
    "WorkflowResourceId",
    "WorkflowResourceRef",
    "WorkflowRevision",
    "WorkflowStatus",
]
