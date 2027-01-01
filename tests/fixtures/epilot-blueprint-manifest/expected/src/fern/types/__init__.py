



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .app_blueprint import AppBlueprint
    from .app_blueprint_source_type import AppBlueprintSourceType
    from .bad_request_error_body import BadRequestErrorBody
    from .blueprint import Blueprint
    from .blueprint_dependencies_sync_job import BlueprintDependenciesSyncJob
    from .blueprint_dependencies_sync_job_status import BlueprintDependenciesSyncJobStatus
    from .blueprint_export_job import BlueprintExportJob
    from .blueprint_export_job_status import BlueprintExportJobStatus
    from .blueprint_id import BlueprintId
    from .blueprint_install_status import BlueprintInstallStatus
    from .blueprint_installation_job import BlueprintInstallationJob
    from .blueprint_installation_job_job_type import BlueprintInstallationJobJobType
    from .blueprint_installation_job_options import BlueprintInstallationJobOptions
    from .blueprint_installation_job_source_blueprint_type import BlueprintInstallationJobSourceBlueprintType
    from .blueprint_installation_job_status import BlueprintInstallationJobStatus
    from .blueprint_installation_job_sync_engine import BlueprintInstallationJobSyncEngine
    from .blueprint_job import (
        BlueprintJob,
        BlueprintJob_DependenciesSync,
        BlueprintJob_Export,
        BlueprintJob_Install,
        BlueprintJob_Restore,
        BlueprintJob_Validate,
        BlueprintJob_Verification,
    )
    from .blueprint_job_event import BlueprintJobEvent
    from .blueprint_job_event_data import BlueprintJobEventData
    from .blueprint_job_event_level import BlueprintJobEventLevel
    from .blueprint_job_id import BlueprintJobId
    from .blueprint_note import BlueprintNote
    from .blueprint_patch import BlueprintPatch
    from .blueprint_patch_status import BlueprintPatchStatus
    from .blueprint_patch_with_results import BlueprintPatchWithResults
    from .blueprint_preview import BlueprintPreview
    from .blueprint_preview_description import BlueprintPreviewDescription
    from .blueprint_preview_required_features import BlueprintPreviewRequiredFeatures
    from .blueprint_preview_source_type import BlueprintPreviewSourceType
    from .blueprint_preview_sync_engine import BlueprintPreviewSyncEngine
    from .blueprint_resource import BlueprintResource
    from .blueprint_resource_id import BlueprintResourceId
    from .blueprint_resource_impact_on_install_item import BlueprintResourceImpactOnInstallItem
    from .blueprint_restore_job import BlueprintRestoreJob
    from .blueprint_restore_job_status import BlueprintRestoreJobStatus
    from .blueprint_restore_job_sync_engine import BlueprintRestoreJobSyncEngine
    from .blueprint_validate_job import BlueprintValidateJob
    from .blueprint_validate_job_status import BlueprintValidateJobStatus
    from .blueprint_verification_job import BlueprintVerificationJob
    from .blueprint_verification_job_status import BlueprintVerificationJobStatus
    from .blueprint_verification_job_sync_engine import BlueprintVerificationJobSyncEngine
    from .bulk_install import BulkInstall
    from .bulk_install_counts import BulkInstallCounts
    from .bulk_install_status import BulkInstallStatus
    from .bulk_install_target import BulkInstallTarget
    from .bulk_install_target_input import BulkInstallTargetInput
    from .bulk_install_target_list import BulkInstallTargetList
    from .caller_identity import CallerIdentity
    from .common_blueprint_fields import CommonBlueprintFields
    from .common_blueprint_fields_deployments_item import CommonBlueprintFieldsDeploymentsItem
    from .common_blueprint_fields_deployments_item_restore_details import (
        CommonBlueprintFieldsDeploymentsItemRestoreDetails,
    )
    from .common_blueprint_fields_deployments_item_restore_details_last_restored_by import (
        CommonBlueprintFieldsDeploymentsItemRestoreDetailsLastRestoredBy,
    )
    from .common_blueprint_fields_deployments_item_restore_details_resource_impact_summary import (
        CommonBlueprintFieldsDeploymentsItemRestoreDetailsResourceImpactSummary,
    )
    from .common_blueprint_fields_deployments_item_restore_details_status import (
        CommonBlueprintFieldsDeploymentsItemRestoreDetailsStatus,
    )
    from .common_blueprint_fields_deployments_item_restore_status import (
        CommonBlueprintFieldsDeploymentsItemRestoreStatus,
    )
    from .common_blueprint_fields_deployments_item_status import CommonBlueprintFieldsDeploymentsItemStatus
    from .common_blueprint_fields_description import CommonBlueprintFieldsDescription
    from .common_blueprint_fields_installation_status import CommonBlueprintFieldsInstallationStatus
    from .common_blueprint_fields_required_features import CommonBlueprintFieldsRequiredFeatures
    from .common_blueprint_job_fields import CommonBlueprintJobFields
    from .common_import_fields import CommonImportFields
    from .common_import_fields_imported_resources import CommonImportFieldsImportedResources
    from .common_manifest_fields import CommonManifestFields
    from .common_manifest_fields_deployed_from import CommonManifestFieldsDeployedFrom
    from .common_manifest_fields_deployed_from_source_organization_type import (
        CommonManifestFieldsDeployedFromSourceOrganizationType,
    )
    from .common_manifest_fields_deployed_to_item import CommonManifestFieldsDeployedToItem
    from .common_manifest_fields_deployed_to_item_destination_organization_type import (
        CommonManifestFieldsDeployedToItemDestinationOrganizationType,
    )
    from .common_markdown_fields import CommonMarkdownFields
    from .common_markdown_fields_markdown import CommonMarkdownFieldsMarkdown
    from .common_resource_node import CommonResourceNode
    from .custom_blueprint import CustomBlueprint
    from .custom_blueprint_source_type import CustomBlueprintSourceType
    from .deployed_blueprint import DeployedBlueprint
    from .deployed_blueprint_source_type import DeployedBlueprintSourceType
    from .deployment_health_report import DeploymentHealthReport
    from .deployment_health_report_status import DeploymentHealthReportStatus
    from .deployment_health_report_summary import DeploymentHealthReportSummary
    from .detect_changes_result import DetectChangesResult
    from .field_diff import FieldDiff
    from .field_diff_diff_type import FieldDiffDiffType
    from .file_blueprint import FileBlueprint
    from .file_blueprint_source_type import FileBlueprintSourceType
    from .formatted_error import FormattedError
    from .formatted_error_codes import FormattedErrorCodes
    from .formatted_error_data import FormattedErrorData
    from .formatted_error_error import FormattedErrorError
    from .health_check_coverage import HealthCheckCoverage
    from .health_check_coverage_check_id import HealthCheckCoverageCheckId
    from .health_check_coverage_scope import HealthCheckCoverageScope
    from .health_check_coverage_status import HealthCheckCoverageStatus
    from .health_finding import HealthFinding
    from .health_finding_check_id import HealthFindingCheckId
    from .health_finding_code import HealthFindingCode
    from .health_finding_evidence import HealthFindingEvidence
    from .health_finding_severity import HealthFindingSeverity
    from .health_resource_type_coverage import HealthResourceTypeCoverage
    from .health_resource_type_coverage_specialized_checks_item import HealthResourceTypeCoverageSpecializedChecksItem
    from .health_scan_coverage import HealthScanCoverage
    from .installed_marketplace_blueprint_item import InstalledMarketplaceBlueprintItem
    from .job import Job
    from .job_id import JobId
    from .job_resources_to_export import JobResourcesToExport
    from .job_resources_to_import import JobResourcesToImport
    from .job_status import JobStatus
    from .latest_blueprint_verification import LatestBlueprintVerification
    from .latest_blueprint_verification_status import LatestBlueprintVerificationStatus
    from .latest_blueprint_verification_sync_engine import LatestBlueprintVerificationSyncEngine
    from .lineage_entry import LineageEntry
    from .lineage_entry_fidelity import LineageEntryFidelity
    from .manifest import Manifest
    from .manifest_id import ManifestId
    from .manifest_item import ManifestItem
    from .manifest_source import ManifestSource
    from .manifest_timestamp_fields import ManifestTimestampFields
    from .marketplace_blueprint import MarketplaceBlueprint
    from .marketplace_blueprint_source_type import MarketplaceBlueprintSourceType
    from .marketplace_listing import MarketplaceListing
    from .marketplace_listing_pricing_type import MarketplaceListingPricingType
    from .marketplace_listing_status import MarketplaceListingStatus
    from .marketplace_listing_version import MarketplaceListingVersion
    from .marketplace_listing_version_status import MarketplaceListingVersionStatus
    from .not_found_error_body import NotFoundErrorBody
    from .org_patch_execution import OrgPatchExecution
    from .org_patch_execution_status import OrgPatchExecutionStatus
    from .patch_field_diff import PatchFieldDiff
    from .patch_field_diff_op import PatchFieldDiffOp
    from .patch_resource_diff import PatchResourceDiff
    from .plan_changes import PlanChanges
    from .plan_changes_item import PlanChangesItem
    from .pre_install_requirements import PreInstallRequirements
    from .resource_node import ResourceNode
    from .resource_node_parents_item import ResourceNodeParentsItem
    from .resource_node_type import ResourceNodeType
    from .resource_replacement import ResourceReplacement
    from .resource_verification_result import ResourceVerificationResult
    from .resource_verification_result_failure_context import ResourceVerificationResultFailureContext
    from .resource_verification_result_status import ResourceVerificationResultStatus
    from .restore_outcome import RestoreOutcome
    from .restore_outcome_item import RestoreOutcomeItem
    from .restore_outcome_item_action import RestoreOutcomeItemAction
    from .restore_outcome_item_co_owned_by_item import RestoreOutcomeItemCoOwnedByItem
    from .restore_outcome_item_protected_by_item import RestoreOutcomeItemProtectedByItem
    from .restore_outcome_item_reason import RestoreOutcomeItemReason
    from .root_resource_node import RootResourceNode
    from .s3reference import S3Reference
    from .selected_resources import SelectedResources
    from .selected_resources_exported_root_resources_item import SelectedResourcesExportedRootResourcesItem
    from .skipped_blueprint_resource import SkippedBlueprintResource
    from .skipped_blueprint_resource_reason import SkippedBlueprintResourceReason
    from .suggest_blueprint_resources_response import SuggestBlueprintResourcesResponse
    from .uniqueness_criteria import UniquenessCriteria
    from .uniqueness_criteria_resource_type import UniquenessCriteriaResourceType
    from .v3resource_progress_entry import V3ResourceProgressEntry
    from .v3resource_progress_entry_status import V3ResourceProgressEntryStatus
    from .verification_summary import VerificationSummary
    from .virtual_resource_node_group import VirtualResourceNodeGroup
_dynamic_imports: typing.Dict[str, str] = {
    "AppBlueprint": ".app_blueprint",
    "AppBlueprintSourceType": ".app_blueprint_source_type",
    "BadRequestErrorBody": ".bad_request_error_body",
    "Blueprint": ".blueprint",
    "BlueprintDependenciesSyncJob": ".blueprint_dependencies_sync_job",
    "BlueprintDependenciesSyncJobStatus": ".blueprint_dependencies_sync_job_status",
    "BlueprintExportJob": ".blueprint_export_job",
    "BlueprintExportJobStatus": ".blueprint_export_job_status",
    "BlueprintId": ".blueprint_id",
    "BlueprintInstallStatus": ".blueprint_install_status",
    "BlueprintInstallationJob": ".blueprint_installation_job",
    "BlueprintInstallationJobJobType": ".blueprint_installation_job_job_type",
    "BlueprintInstallationJobOptions": ".blueprint_installation_job_options",
    "BlueprintInstallationJobSourceBlueprintType": ".blueprint_installation_job_source_blueprint_type",
    "BlueprintInstallationJobStatus": ".blueprint_installation_job_status",
    "BlueprintInstallationJobSyncEngine": ".blueprint_installation_job_sync_engine",
    "BlueprintJob": ".blueprint_job",
    "BlueprintJobEvent": ".blueprint_job_event",
    "BlueprintJobEventData": ".blueprint_job_event_data",
    "BlueprintJobEventLevel": ".blueprint_job_event_level",
    "BlueprintJobId": ".blueprint_job_id",
    "BlueprintJob_DependenciesSync": ".blueprint_job",
    "BlueprintJob_Export": ".blueprint_job",
    "BlueprintJob_Install": ".blueprint_job",
    "BlueprintJob_Restore": ".blueprint_job",
    "BlueprintJob_Validate": ".blueprint_job",
    "BlueprintJob_Verification": ".blueprint_job",
    "BlueprintNote": ".blueprint_note",
    "BlueprintPatch": ".blueprint_patch",
    "BlueprintPatchStatus": ".blueprint_patch_status",
    "BlueprintPatchWithResults": ".blueprint_patch_with_results",
    "BlueprintPreview": ".blueprint_preview",
    "BlueprintPreviewDescription": ".blueprint_preview_description",
    "BlueprintPreviewRequiredFeatures": ".blueprint_preview_required_features",
    "BlueprintPreviewSourceType": ".blueprint_preview_source_type",
    "BlueprintPreviewSyncEngine": ".blueprint_preview_sync_engine",
    "BlueprintResource": ".blueprint_resource",
    "BlueprintResourceId": ".blueprint_resource_id",
    "BlueprintResourceImpactOnInstallItem": ".blueprint_resource_impact_on_install_item",
    "BlueprintRestoreJob": ".blueprint_restore_job",
    "BlueprintRestoreJobStatus": ".blueprint_restore_job_status",
    "BlueprintRestoreJobSyncEngine": ".blueprint_restore_job_sync_engine",
    "BlueprintValidateJob": ".blueprint_validate_job",
    "BlueprintValidateJobStatus": ".blueprint_validate_job_status",
    "BlueprintVerificationJob": ".blueprint_verification_job",
    "BlueprintVerificationJobStatus": ".blueprint_verification_job_status",
    "BlueprintVerificationJobSyncEngine": ".blueprint_verification_job_sync_engine",
    "BulkInstall": ".bulk_install",
    "BulkInstallCounts": ".bulk_install_counts",
    "BulkInstallStatus": ".bulk_install_status",
    "BulkInstallTarget": ".bulk_install_target",
    "BulkInstallTargetInput": ".bulk_install_target_input",
    "BulkInstallTargetList": ".bulk_install_target_list",
    "CallerIdentity": ".caller_identity",
    "CommonBlueprintFields": ".common_blueprint_fields",
    "CommonBlueprintFieldsDeploymentsItem": ".common_blueprint_fields_deployments_item",
    "CommonBlueprintFieldsDeploymentsItemRestoreDetails": ".common_blueprint_fields_deployments_item_restore_details",
    "CommonBlueprintFieldsDeploymentsItemRestoreDetailsLastRestoredBy": ".common_blueprint_fields_deployments_item_restore_details_last_restored_by",
    "CommonBlueprintFieldsDeploymentsItemRestoreDetailsResourceImpactSummary": ".common_blueprint_fields_deployments_item_restore_details_resource_impact_summary",
    "CommonBlueprintFieldsDeploymentsItemRestoreDetailsStatus": ".common_blueprint_fields_deployments_item_restore_details_status",
    "CommonBlueprintFieldsDeploymentsItemRestoreStatus": ".common_blueprint_fields_deployments_item_restore_status",
    "CommonBlueprintFieldsDeploymentsItemStatus": ".common_blueprint_fields_deployments_item_status",
    "CommonBlueprintFieldsDescription": ".common_blueprint_fields_description",
    "CommonBlueprintFieldsInstallationStatus": ".common_blueprint_fields_installation_status",
    "CommonBlueprintFieldsRequiredFeatures": ".common_blueprint_fields_required_features",
    "CommonBlueprintJobFields": ".common_blueprint_job_fields",
    "CommonImportFields": ".common_import_fields",
    "CommonImportFieldsImportedResources": ".common_import_fields_imported_resources",
    "CommonManifestFields": ".common_manifest_fields",
    "CommonManifestFieldsDeployedFrom": ".common_manifest_fields_deployed_from",
    "CommonManifestFieldsDeployedFromSourceOrganizationType": ".common_manifest_fields_deployed_from_source_organization_type",
    "CommonManifestFieldsDeployedToItem": ".common_manifest_fields_deployed_to_item",
    "CommonManifestFieldsDeployedToItemDestinationOrganizationType": ".common_manifest_fields_deployed_to_item_destination_organization_type",
    "CommonMarkdownFields": ".common_markdown_fields",
    "CommonMarkdownFieldsMarkdown": ".common_markdown_fields_markdown",
    "CommonResourceNode": ".common_resource_node",
    "CustomBlueprint": ".custom_blueprint",
    "CustomBlueprintSourceType": ".custom_blueprint_source_type",
    "DeployedBlueprint": ".deployed_blueprint",
    "DeployedBlueprintSourceType": ".deployed_blueprint_source_type",
    "DeploymentHealthReport": ".deployment_health_report",
    "DeploymentHealthReportStatus": ".deployment_health_report_status",
    "DeploymentHealthReportSummary": ".deployment_health_report_summary",
    "DetectChangesResult": ".detect_changes_result",
    "FieldDiff": ".field_diff",
    "FieldDiffDiffType": ".field_diff_diff_type",
    "FileBlueprint": ".file_blueprint",
    "FileBlueprintSourceType": ".file_blueprint_source_type",
    "FormattedError": ".formatted_error",
    "FormattedErrorCodes": ".formatted_error_codes",
    "FormattedErrorData": ".formatted_error_data",
    "FormattedErrorError": ".formatted_error_error",
    "HealthCheckCoverage": ".health_check_coverage",
    "HealthCheckCoverageCheckId": ".health_check_coverage_check_id",
    "HealthCheckCoverageScope": ".health_check_coverage_scope",
    "HealthCheckCoverageStatus": ".health_check_coverage_status",
    "HealthFinding": ".health_finding",
    "HealthFindingCheckId": ".health_finding_check_id",
    "HealthFindingCode": ".health_finding_code",
    "HealthFindingEvidence": ".health_finding_evidence",
    "HealthFindingSeverity": ".health_finding_severity",
    "HealthResourceTypeCoverage": ".health_resource_type_coverage",
    "HealthResourceTypeCoverageSpecializedChecksItem": ".health_resource_type_coverage_specialized_checks_item",
    "HealthScanCoverage": ".health_scan_coverage",
    "InstalledMarketplaceBlueprintItem": ".installed_marketplace_blueprint_item",
    "Job": ".job",
    "JobId": ".job_id",
    "JobResourcesToExport": ".job_resources_to_export",
    "JobResourcesToImport": ".job_resources_to_import",
    "JobStatus": ".job_status",
    "LatestBlueprintVerification": ".latest_blueprint_verification",
    "LatestBlueprintVerificationStatus": ".latest_blueprint_verification_status",
    "LatestBlueprintVerificationSyncEngine": ".latest_blueprint_verification_sync_engine",
    "LineageEntry": ".lineage_entry",
    "LineageEntryFidelity": ".lineage_entry_fidelity",
    "Manifest": ".manifest",
    "ManifestId": ".manifest_id",
    "ManifestItem": ".manifest_item",
    "ManifestSource": ".manifest_source",
    "ManifestTimestampFields": ".manifest_timestamp_fields",
    "MarketplaceBlueprint": ".marketplace_blueprint",
    "MarketplaceBlueprintSourceType": ".marketplace_blueprint_source_type",
    "MarketplaceListing": ".marketplace_listing",
    "MarketplaceListingPricingType": ".marketplace_listing_pricing_type",
    "MarketplaceListingStatus": ".marketplace_listing_status",
    "MarketplaceListingVersion": ".marketplace_listing_version",
    "MarketplaceListingVersionStatus": ".marketplace_listing_version_status",
    "NotFoundErrorBody": ".not_found_error_body",
    "OrgPatchExecution": ".org_patch_execution",
    "OrgPatchExecutionStatus": ".org_patch_execution_status",
    "PatchFieldDiff": ".patch_field_diff",
    "PatchFieldDiffOp": ".patch_field_diff_op",
    "PatchResourceDiff": ".patch_resource_diff",
    "PlanChanges": ".plan_changes",
    "PlanChangesItem": ".plan_changes_item",
    "PreInstallRequirements": ".pre_install_requirements",
    "ResourceNode": ".resource_node",
    "ResourceNodeParentsItem": ".resource_node_parents_item",
    "ResourceNodeType": ".resource_node_type",
    "ResourceReplacement": ".resource_replacement",
    "ResourceVerificationResult": ".resource_verification_result",
    "ResourceVerificationResultFailureContext": ".resource_verification_result_failure_context",
    "ResourceVerificationResultStatus": ".resource_verification_result_status",
    "RestoreOutcome": ".restore_outcome",
    "RestoreOutcomeItem": ".restore_outcome_item",
    "RestoreOutcomeItemAction": ".restore_outcome_item_action",
    "RestoreOutcomeItemCoOwnedByItem": ".restore_outcome_item_co_owned_by_item",
    "RestoreOutcomeItemProtectedByItem": ".restore_outcome_item_protected_by_item",
    "RestoreOutcomeItemReason": ".restore_outcome_item_reason",
    "RootResourceNode": ".root_resource_node",
    "S3Reference": ".s3reference",
    "SelectedResources": ".selected_resources",
    "SelectedResourcesExportedRootResourcesItem": ".selected_resources_exported_root_resources_item",
    "SkippedBlueprintResource": ".skipped_blueprint_resource",
    "SkippedBlueprintResourceReason": ".skipped_blueprint_resource_reason",
    "SuggestBlueprintResourcesResponse": ".suggest_blueprint_resources_response",
    "UniquenessCriteria": ".uniqueness_criteria",
    "UniquenessCriteriaResourceType": ".uniqueness_criteria_resource_type",
    "V3ResourceProgressEntry": ".v3resource_progress_entry",
    "V3ResourceProgressEntryStatus": ".v3resource_progress_entry_status",
    "VerificationSummary": ".verification_summary",
    "VirtualResourceNodeGroup": ".virtual_resource_node_group",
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
    "AppBlueprint",
    "AppBlueprintSourceType",
    "BadRequestErrorBody",
    "Blueprint",
    "BlueprintDependenciesSyncJob",
    "BlueprintDependenciesSyncJobStatus",
    "BlueprintExportJob",
    "BlueprintExportJobStatus",
    "BlueprintId",
    "BlueprintInstallStatus",
    "BlueprintInstallationJob",
    "BlueprintInstallationJobJobType",
    "BlueprintInstallationJobOptions",
    "BlueprintInstallationJobSourceBlueprintType",
    "BlueprintInstallationJobStatus",
    "BlueprintInstallationJobSyncEngine",
    "BlueprintJob",
    "BlueprintJobEvent",
    "BlueprintJobEventData",
    "BlueprintJobEventLevel",
    "BlueprintJobId",
    "BlueprintJob_DependenciesSync",
    "BlueprintJob_Export",
    "BlueprintJob_Install",
    "BlueprintJob_Restore",
    "BlueprintJob_Validate",
    "BlueprintJob_Verification",
    "BlueprintNote",
    "BlueprintPatch",
    "BlueprintPatchStatus",
    "BlueprintPatchWithResults",
    "BlueprintPreview",
    "BlueprintPreviewDescription",
    "BlueprintPreviewRequiredFeatures",
    "BlueprintPreviewSourceType",
    "BlueprintPreviewSyncEngine",
    "BlueprintResource",
    "BlueprintResourceId",
    "BlueprintResourceImpactOnInstallItem",
    "BlueprintRestoreJob",
    "BlueprintRestoreJobStatus",
    "BlueprintRestoreJobSyncEngine",
    "BlueprintValidateJob",
    "BlueprintValidateJobStatus",
    "BlueprintVerificationJob",
    "BlueprintVerificationJobStatus",
    "BlueprintVerificationJobSyncEngine",
    "BulkInstall",
    "BulkInstallCounts",
    "BulkInstallStatus",
    "BulkInstallTarget",
    "BulkInstallTargetInput",
    "BulkInstallTargetList",
    "CallerIdentity",
    "CommonBlueprintFields",
    "CommonBlueprintFieldsDeploymentsItem",
    "CommonBlueprintFieldsDeploymentsItemRestoreDetails",
    "CommonBlueprintFieldsDeploymentsItemRestoreDetailsLastRestoredBy",
    "CommonBlueprintFieldsDeploymentsItemRestoreDetailsResourceImpactSummary",
    "CommonBlueprintFieldsDeploymentsItemRestoreDetailsStatus",
    "CommonBlueprintFieldsDeploymentsItemRestoreStatus",
    "CommonBlueprintFieldsDeploymentsItemStatus",
    "CommonBlueprintFieldsDescription",
    "CommonBlueprintFieldsInstallationStatus",
    "CommonBlueprintFieldsRequiredFeatures",
    "CommonBlueprintJobFields",
    "CommonImportFields",
    "CommonImportFieldsImportedResources",
    "CommonManifestFields",
    "CommonManifestFieldsDeployedFrom",
    "CommonManifestFieldsDeployedFromSourceOrganizationType",
    "CommonManifestFieldsDeployedToItem",
    "CommonManifestFieldsDeployedToItemDestinationOrganizationType",
    "CommonMarkdownFields",
    "CommonMarkdownFieldsMarkdown",
    "CommonResourceNode",
    "CustomBlueprint",
    "CustomBlueprintSourceType",
    "DeployedBlueprint",
    "DeployedBlueprintSourceType",
    "DeploymentHealthReport",
    "DeploymentHealthReportStatus",
    "DeploymentHealthReportSummary",
    "DetectChangesResult",
    "FieldDiff",
    "FieldDiffDiffType",
    "FileBlueprint",
    "FileBlueprintSourceType",
    "FormattedError",
    "FormattedErrorCodes",
    "FormattedErrorData",
    "FormattedErrorError",
    "HealthCheckCoverage",
    "HealthCheckCoverageCheckId",
    "HealthCheckCoverageScope",
    "HealthCheckCoverageStatus",
    "HealthFinding",
    "HealthFindingCheckId",
    "HealthFindingCode",
    "HealthFindingEvidence",
    "HealthFindingSeverity",
    "HealthResourceTypeCoverage",
    "HealthResourceTypeCoverageSpecializedChecksItem",
    "HealthScanCoverage",
    "InstalledMarketplaceBlueprintItem",
    "Job",
    "JobId",
    "JobResourcesToExport",
    "JobResourcesToImport",
    "JobStatus",
    "LatestBlueprintVerification",
    "LatestBlueprintVerificationStatus",
    "LatestBlueprintVerificationSyncEngine",
    "LineageEntry",
    "LineageEntryFidelity",
    "Manifest",
    "ManifestId",
    "ManifestItem",
    "ManifestSource",
    "ManifestTimestampFields",
    "MarketplaceBlueprint",
    "MarketplaceBlueprintSourceType",
    "MarketplaceListing",
    "MarketplaceListingPricingType",
    "MarketplaceListingStatus",
    "MarketplaceListingVersion",
    "MarketplaceListingVersionStatus",
    "NotFoundErrorBody",
    "OrgPatchExecution",
    "OrgPatchExecutionStatus",
    "PatchFieldDiff",
    "PatchFieldDiffOp",
    "PatchResourceDiff",
    "PlanChanges",
    "PlanChangesItem",
    "PreInstallRequirements",
    "ResourceNode",
    "ResourceNodeParentsItem",
    "ResourceNodeType",
    "ResourceReplacement",
    "ResourceVerificationResult",
    "ResourceVerificationResultFailureContext",
    "ResourceVerificationResultStatus",
    "RestoreOutcome",
    "RestoreOutcomeItem",
    "RestoreOutcomeItemAction",
    "RestoreOutcomeItemCoOwnedByItem",
    "RestoreOutcomeItemProtectedByItem",
    "RestoreOutcomeItemReason",
    "RootResourceNode",
    "S3Reference",
    "SelectedResources",
    "SelectedResourcesExportedRootResourcesItem",
    "SkippedBlueprintResource",
    "SkippedBlueprintResourceReason",
    "SuggestBlueprintResourcesResponse",
    "UniquenessCriteria",
    "UniquenessCriteriaResourceType",
    "V3ResourceProgressEntry",
    "V3ResourceProgressEntryStatus",
    "VerificationSummary",
    "VirtualResourceNodeGroup",
]
