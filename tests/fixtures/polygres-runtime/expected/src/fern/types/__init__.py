



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .app_schemas_responses_error_body import AppSchemasResponsesErrorBody
    from .bulk_point_keys_request import BulkPointKeysRequest
    from .capabilities_response import CapabilitiesResponse
    from .capabilities_response_contract_version import CapabilitiesResponseContractVersion
    from .capabilities_response_product_status import CapabilitiesResponseProductStatus
    from .change_text_operation_v1text_operations_operation_id_action_post_request_action import (
        ChangeTextOperationV1TextOperationsOperationIdActionPostRequestAction,
    )
    from .chunking import Chunking
    from .chunking_mode import ChunkingMode
    from .collection_alias import CollectionAlias
    from .collection_alias_drop_response import CollectionAliasDropResponse
    from .collection_alias_list_response import CollectionAliasListResponse
    from .collection_alias_response import CollectionAliasResponse
    from .collection_create_request import CollectionCreateRequest
    from .collection_get_response import CollectionGetResponse
    from .collection_limits import CollectionLimits
    from .collection_limits_response import CollectionLimitsResponse
    from .collection_list_response import CollectionListResponse
    from .collection_set_default_request import CollectionSetDefaultRequest
    from .collection_status_response import CollectionStatusResponse
    from .collection_status_response_point_reconciliation_status import (
        CollectionStatusResponsePointReconciliationStatus,
    )
    from .collection_status_response_serving_status import CollectionStatusResponseServingStatus
    from .collection_status_response_status import CollectionStatusResponseStatus
    from .collection_update_request import CollectionUpdateRequest
    from .collection_vectors_response import CollectionVectorsResponse
    from .context_collection import ContextCollection
    from .context_collection_point_reconciliation_status import ContextCollectionPointReconciliationStatus
    from .context_collection_status import ContextCollectionStatus
    from .context_collection_vector import ContextCollectionVector
    from .context_collection_vector_index_status import ContextCollectionVectorIndexStatus
    from .context_collection_vector_vector_type_owner import ContextCollectionVectorVectorTypeOwner
    from .context_diagnostic_check_status import ContextDiagnosticCheckStatus
    from .context_diagnostic_status import ContextDiagnosticStatus
    from .context_error_body import ContextErrorBody
    from .context_error_envelope import ContextErrorEnvelope
    from .context_filter_kind import ContextFilterKind
    from .context_graph_direction import ContextGraphDirection
    from .context_graph_hybrid_result import ContextGraphHybridResult
    from .context_graph_hybrid_result_mode import ContextGraphHybridResultMode
    from .context_graph_hybrid_result_score_kind import ContextGraphHybridResultScoreKind
    from .context_index_kind import ContextIndexKind
    from .context_index_status import ContextIndexStatus
    from .context_joint_response import ContextJointResponse
    from .context_joint_response_mode import ContextJointResponseMode
    from .context_joint_result import ContextJointResult
    from .context_joint_result_score_kind import ContextJointResultScoreKind
    from .context_lane import ContextLane
    from .context_metric import ContextMetric
    from .context_onboarding_candidate import ContextOnboardingCandidate
    from .context_onboarding_response import ContextOnboardingResponse
    from .context_onboarding_response_status import ContextOnboardingResponseStatus
    from .context_onboarding_status import ContextOnboardingStatus
    from .context_operation import ContextOperation
    from .context_operation_failure import ContextOperationFailure
    from .context_operation_kind import ContextOperationKind
    from .context_operation_status import ContextOperationStatus
    from .context_point_discovery_request import ContextPointDiscoveryRequest
    from .context_point_reconciliation_status import ContextPointReconciliationStatus
    from .context_query_plan import ContextQueryPlan
    from .context_query_plan_kind import ContextQueryPlanKind
    from .context_query_plan_vector import ContextQueryPlanVector
    from .context_ranked_mode import ContextRankedMode
    from .context_recall_status import ContextRecallStatus
    from .context_recommended_action import ContextRecommendedAction
    from .context_score_kind import ContextScoreKind
    from .context_search_result import ContextSearchResult
    from .context_search_result_score_kind import ContextSearchResultScoreKind
    from .context_serving_status import ContextServingStatus
    from .context_source_classification import ContextSourceClassification
    from .context_source_identity import ContextSourceIdentity
    from .context_source_mode import ContextSourceMode
    from .context_source_request import ContextSourceRequest
    from .context_source_request_source_key_column import ContextSourceRequestSourceKeyColumn
    from .context_text_hybrid_result import ContextTextHybridResult
    from .context_text_hybrid_result_score_kind import ContextTextHybridResultScoreKind
    from .context_vector_request import ContextVectorRequest
    from .context_verification_check_status import ContextVerificationCheckStatus
    from .context_warning import ContextWarning
    from .context_warning_details_value import ContextWarningDetailsValue
    from .count_response import CountResponse
    from .deletion_plan import DeletionPlan
    from .diagnostic_check import DiagnosticCheck
    from .diagnostic_check_status import DiagnosticCheckStatus
    from .diagnostics_response import DiagnosticsResponse
    from .diagnostics_response_overall_status import DiagnosticsResponseOverallStatus
    from .discovery_candidate import DiscoveryCandidate
    from .discovery_candidate_classification import DiscoveryCandidateClassification
    from .discovery_column import DiscoveryColumn
    from .discovery_reason import DiscoveryReason
    from .discovery_response import DiscoveryResponse
    from .discovery_source import DiscoverySource
    from .discovery_vector import DiscoveryVector
    from .embedding_chunking_recovery import EmbeddingChunkingRecovery
    from .embedding_chunking_sample import EmbeddingChunkingSample
    from .embedding_configuration import EmbeddingConfiguration
    from .embedding_configuration_create import EmbeddingConfigurationCreate
    from .embedding_configuration_settings import EmbeddingConfigurationSettings
    from .embedding_issue import EmbeddingIssue
    from .embedding_issue_action import EmbeddingIssueAction
    from .embedding_issue_reason import EmbeddingIssueReason
    from .embedding_issue_row import EmbeddingIssueRow
    from .embedding_issue_row_reason import EmbeddingIssueRowReason
    from .embedding_issue_rows import EmbeddingIssueRows
    from .embedding_issue_state import EmbeddingIssueState
    from .embedding_migration_row import EmbeddingMigrationRow
    from .embedding_migrations_response import EmbeddingMigrationsResponse
    from .embedding_preview import EmbeddingPreview
    from .embedding_progress import EmbeddingProgress
    from .embedding_status import EmbeddingStatus
    from .embedding_usage import EmbeddingUsage
    from .embedding_usage_period_kind import EmbeddingUsagePeriodKind
    from .empty_request import EmptyRequest
    from .entity_ref import EntityRef
    from .error_envelope import ErrorEnvelope
    from .existing_text_tsvector_setup_request import ExistingTextTsvectorSetupRequest
    from .facet_value import FacetValue
    from .facets_response import FacetsResponse
    from .filter_list_response import FilterListResponse
    from .filter_registration import FilterRegistration
    from .fusion_metadata import FusionMetadata
    from .fusion_metadata_method import FusionMetadataMethod
    from .generated_text_tsvector_setup_request import GeneratedTextTsvectorSetupRequest
    from .graph_connection_request_direction import GraphConnectionRequestDirection
    from .graph_expand_request import GraphExpandRequest
    from .graph_expand_request_direction import GraphExpandRequestDirection
    from .graph_filter_column_request import GraphFilterColumnRequest
    from .graph_filter_column_request_type import GraphFilterColumnRequestType
    from .graph_lane import GraphLane
    from .graph_path_request_direction import GraphPathRequestDirection
    from .graph_registered_relationship_request import GraphRegisteredRelationshipRequest
    from .graph_registered_table_request import GraphRegisteredTableRequest
    from .graph_start import GraphStart
    from .graph_system_settings_request_graph_oom_action import GraphSystemSettingsRequestGraphOomAction
    from .graph_table_ref import GraphTableRef
    from .hnsw_record_limits import HnswRecordLimits
    from .http_validation_error import HttpValidationError
    from .hybrid_request import HybridRequest
    from .hybrid_request_direction import HybridRequestDirection
    from .index_advisor_response import IndexAdvisorResponse
    from .index_advisor_row import IndexAdvisorRow
    from .index_diagnostics_response import IndexDiagnosticsResponse
    from .index_diagnostics_row import IndexDiagnosticsRow
    from .index_memory_estimate_response import IndexMemoryEstimateResponse
    from .index_memory_estimate_row import IndexMemoryEstimateRow
    from .index_status_response import IndexStatusResponse
    from .index_status_row import IndexStatusRow
    from .joint_fusion_metadata import JointFusionMetadata
    from .joint_fusion_metadata_method import JointFusionMetadataMethod
    from .joint_fusion_weights import JointFusionWeights
    from .joint_graph_lane import JointGraphLane
    from .joint_score_breakdown import JointScoreBreakdown
    from .joint_trace import JointTrace
    from .joint_weights import JointWeights
    from .jsonb_filter_path_request import JsonbFilterPathRequest
    from .lexical_lane import LexicalLane
    from .model_public import ModelPublic
    from .model_usage import ModelUsage
    from .model_version_row import ModelVersionRow
    from .model_versions_response import ModelVersionsResponse
    from .operation_envelope import OperationEnvelope
    from .operation_list_response import OperationListResponse
    from .optimization_status_response import OptimizationStatusResponse
    from .optimization_status_row import OptimizationStatusRow
    from .payload_mutation_response import PayloadMutationResponse
    from .payload_mutation_result import PayloadMutationResult
    from .pg_context_collection_info import PgContextCollectionInfo
    from .pg_context_collection_info_response import PgContextCollectionInfoResponse
    from .pg_context_compatibility_capabilities import PgContextCompatibilityCapabilities
    from .pg_context_compatibility_capabilities_target_version import PgContextCompatibilityCapabilitiesTargetVersion
    from .pg_context_scored_point import PgContextScoredPoint
    from .pg_context_scored_response import PgContextScoredResponse
    from .pg_context_vector_metadata import PgContextVectorMetadata
    from .point_batch_progress import PointBatchProgress
    from .point_batch_response import PointBatchResponse
    from .point_keys_request import PointKeysRequest
    from .point_mapping import PointMapping
    from .point_mutation_response import PointMutationResponse
    from .point_scroll_response import PointScrollResponse
    from .point_status_response import PointStatusResponse
    from .point_status_response_status import PointStatusResponseStatus
    from .polygres_lib_context_models_error_body import PolygresLibContextModelsErrorBody
    from .preflight_blocker import PreflightBlocker
    from .preflight_check import PreflightCheck
    from .preflight_ownership import PreflightOwnership
    from .preflight_response import PreflightResponse
    from .preflight_response_classification import PreflightResponseClassification
    from .processing_mode import ProcessingMode
    from .query_cohort_stats_response import QueryCohortStatsResponse
    from .query_cohort_stats_row import QueryCohortStatsRow
    from .query_execution_response import QueryExecutionResponse
    from .query_execution_result import QueryExecutionResult
    from .query_execution_stats_response import QueryExecutionStatsResponse
    from .query_execution_stats_row import QueryExecutionStatsRow
    from .query_explain_response import QueryExplainResponse
    from .query_explain_row import QueryExplainRow
    from .rank_fusion_weights import RankFusionWeights
    from .ranked_collection import RankedCollection
    from .ranked_response import RankedResponse
    from .ranked_response_mode import RankedResponseMode
    from .ranked_response_results_item import RankedResponseResultsItem
    from .raw_vector_search_response import RawVectorSearchResponse
    from .raw_vector_search_result import RawVectorSearchResult
    from .recall_check_response import RecallCheckResponse
    from .recall_check_response_status import RecallCheckResponseStatus
    from .recommended_action import RecommendedAction
    from .relationship import Relationship
    from .relationship_direction import RelationshipDirection
    from .row_context_error import RowContextError
    from .row_context_reconciliation_result import RowContextReconciliationResult
    from .row_context_reconciliation_result_status import RowContextReconciliationResultStatus
    from .row_context_request import RowContextRequest
    from .row_validation_context import RowValidationContext
    from .row_write_request import RowWriteRequest
    from .row_write_request_mode import RowWriteRequestMode
    from .row_write_result import RowWriteResult
    from .row_write_result_operation import RowWriteResultOperation
    from .row_write_result_status import RowWriteResultStatus
    from .row_write_validation import RowWriteValidation
    from .row_write_validation_operation import RowWriteValidationOperation
    from .runtime_capabilities import RuntimeCapabilities
    from .telemetry_response import TelemetryResponse
    from .telemetry_row import TelemetryRow
    from .text_configuration_create_request import TextConfigurationCreateRequest
    from .text_configuration_create_request_search_kind import TextConfigurationCreateRequestSearchKind
    from .text_configuration_create_request_tsvector import (
        TextConfigurationCreateRequestTsvector,
        TextConfigurationCreateRequestTsvector_Existing,
        TextConfigurationCreateRequestTsvector_Generate,
    )
    from .text_search_request import TextSearchRequest
    from .usage_bucket import UsageBucket
    from .usage_kind import UsageKind
    from .vacuum_advice_response import VacuumAdviceResponse
    from .vacuum_advice_row import VacuumAdviceRow
    from .validation_error import ValidationError
    from .validation_error_loc_item import ValidationErrorLocItem
    from .vector_configuration_create_request_index_kind import VectorConfigurationCreateRequestIndexKind
    from .vector_configuration_create_request_metric import VectorConfigurationCreateRequestMetric
    from .vector_configuration_patch_request_metric import VectorConfigurationPatchRequestMetric
    from .vector_configure_response import VectorConfigureResponse
    from .verification_check import VerificationCheck
    from .verification_check_status import VerificationCheckStatus
    from .verification_response import VerificationResponse
_dynamic_imports: typing.Dict[str, str] = {
    "AppSchemasResponsesErrorBody": ".app_schemas_responses_error_body",
    "BulkPointKeysRequest": ".bulk_point_keys_request",
    "CapabilitiesResponse": ".capabilities_response",
    "CapabilitiesResponseContractVersion": ".capabilities_response_contract_version",
    "CapabilitiesResponseProductStatus": ".capabilities_response_product_status",
    "ChangeTextOperationV1TextOperationsOperationIdActionPostRequestAction": ".change_text_operation_v1text_operations_operation_id_action_post_request_action",
    "Chunking": ".chunking",
    "ChunkingMode": ".chunking_mode",
    "CollectionAlias": ".collection_alias",
    "CollectionAliasDropResponse": ".collection_alias_drop_response",
    "CollectionAliasListResponse": ".collection_alias_list_response",
    "CollectionAliasResponse": ".collection_alias_response",
    "CollectionCreateRequest": ".collection_create_request",
    "CollectionGetResponse": ".collection_get_response",
    "CollectionLimits": ".collection_limits",
    "CollectionLimitsResponse": ".collection_limits_response",
    "CollectionListResponse": ".collection_list_response",
    "CollectionSetDefaultRequest": ".collection_set_default_request",
    "CollectionStatusResponse": ".collection_status_response",
    "CollectionStatusResponsePointReconciliationStatus": ".collection_status_response_point_reconciliation_status",
    "CollectionStatusResponseServingStatus": ".collection_status_response_serving_status",
    "CollectionStatusResponseStatus": ".collection_status_response_status",
    "CollectionUpdateRequest": ".collection_update_request",
    "CollectionVectorsResponse": ".collection_vectors_response",
    "ContextCollection": ".context_collection",
    "ContextCollectionPointReconciliationStatus": ".context_collection_point_reconciliation_status",
    "ContextCollectionStatus": ".context_collection_status",
    "ContextCollectionVector": ".context_collection_vector",
    "ContextCollectionVectorIndexStatus": ".context_collection_vector_index_status",
    "ContextCollectionVectorVectorTypeOwner": ".context_collection_vector_vector_type_owner",
    "ContextDiagnosticCheckStatus": ".context_diagnostic_check_status",
    "ContextDiagnosticStatus": ".context_diagnostic_status",
    "ContextErrorBody": ".context_error_body",
    "ContextErrorEnvelope": ".context_error_envelope",
    "ContextFilterKind": ".context_filter_kind",
    "ContextGraphDirection": ".context_graph_direction",
    "ContextGraphHybridResult": ".context_graph_hybrid_result",
    "ContextGraphHybridResultMode": ".context_graph_hybrid_result_mode",
    "ContextGraphHybridResultScoreKind": ".context_graph_hybrid_result_score_kind",
    "ContextIndexKind": ".context_index_kind",
    "ContextIndexStatus": ".context_index_status",
    "ContextJointResponse": ".context_joint_response",
    "ContextJointResponseMode": ".context_joint_response_mode",
    "ContextJointResult": ".context_joint_result",
    "ContextJointResultScoreKind": ".context_joint_result_score_kind",
    "ContextLane": ".context_lane",
    "ContextMetric": ".context_metric",
    "ContextOnboardingCandidate": ".context_onboarding_candidate",
    "ContextOnboardingResponse": ".context_onboarding_response",
    "ContextOnboardingResponseStatus": ".context_onboarding_response_status",
    "ContextOnboardingStatus": ".context_onboarding_status",
    "ContextOperation": ".context_operation",
    "ContextOperationFailure": ".context_operation_failure",
    "ContextOperationKind": ".context_operation_kind",
    "ContextOperationStatus": ".context_operation_status",
    "ContextPointDiscoveryRequest": ".context_point_discovery_request",
    "ContextPointReconciliationStatus": ".context_point_reconciliation_status",
    "ContextQueryPlan": ".context_query_plan",
    "ContextQueryPlanKind": ".context_query_plan_kind",
    "ContextQueryPlanVector": ".context_query_plan_vector",
    "ContextRankedMode": ".context_ranked_mode",
    "ContextRecallStatus": ".context_recall_status",
    "ContextRecommendedAction": ".context_recommended_action",
    "ContextScoreKind": ".context_score_kind",
    "ContextSearchResult": ".context_search_result",
    "ContextSearchResultScoreKind": ".context_search_result_score_kind",
    "ContextServingStatus": ".context_serving_status",
    "ContextSourceClassification": ".context_source_classification",
    "ContextSourceIdentity": ".context_source_identity",
    "ContextSourceMode": ".context_source_mode",
    "ContextSourceRequest": ".context_source_request",
    "ContextSourceRequestSourceKeyColumn": ".context_source_request_source_key_column",
    "ContextTextHybridResult": ".context_text_hybrid_result",
    "ContextTextHybridResultScoreKind": ".context_text_hybrid_result_score_kind",
    "ContextVectorRequest": ".context_vector_request",
    "ContextVerificationCheckStatus": ".context_verification_check_status",
    "ContextWarning": ".context_warning",
    "ContextWarningDetailsValue": ".context_warning_details_value",
    "CountResponse": ".count_response",
    "DeletionPlan": ".deletion_plan",
    "DiagnosticCheck": ".diagnostic_check",
    "DiagnosticCheckStatus": ".diagnostic_check_status",
    "DiagnosticsResponse": ".diagnostics_response",
    "DiagnosticsResponseOverallStatus": ".diagnostics_response_overall_status",
    "DiscoveryCandidate": ".discovery_candidate",
    "DiscoveryCandidateClassification": ".discovery_candidate_classification",
    "DiscoveryColumn": ".discovery_column",
    "DiscoveryReason": ".discovery_reason",
    "DiscoveryResponse": ".discovery_response",
    "DiscoverySource": ".discovery_source",
    "DiscoveryVector": ".discovery_vector",
    "EmbeddingChunkingRecovery": ".embedding_chunking_recovery",
    "EmbeddingChunkingSample": ".embedding_chunking_sample",
    "EmbeddingConfiguration": ".embedding_configuration",
    "EmbeddingConfigurationCreate": ".embedding_configuration_create",
    "EmbeddingConfigurationSettings": ".embedding_configuration_settings",
    "EmbeddingIssue": ".embedding_issue",
    "EmbeddingIssueAction": ".embedding_issue_action",
    "EmbeddingIssueReason": ".embedding_issue_reason",
    "EmbeddingIssueRow": ".embedding_issue_row",
    "EmbeddingIssueRowReason": ".embedding_issue_row_reason",
    "EmbeddingIssueRows": ".embedding_issue_rows",
    "EmbeddingIssueState": ".embedding_issue_state",
    "EmbeddingMigrationRow": ".embedding_migration_row",
    "EmbeddingMigrationsResponse": ".embedding_migrations_response",
    "EmbeddingPreview": ".embedding_preview",
    "EmbeddingProgress": ".embedding_progress",
    "EmbeddingStatus": ".embedding_status",
    "EmbeddingUsage": ".embedding_usage",
    "EmbeddingUsagePeriodKind": ".embedding_usage_period_kind",
    "EmptyRequest": ".empty_request",
    "EntityRef": ".entity_ref",
    "ErrorEnvelope": ".error_envelope",
    "ExistingTextTsvectorSetupRequest": ".existing_text_tsvector_setup_request",
    "FacetValue": ".facet_value",
    "FacetsResponse": ".facets_response",
    "FilterListResponse": ".filter_list_response",
    "FilterRegistration": ".filter_registration",
    "FusionMetadata": ".fusion_metadata",
    "FusionMetadataMethod": ".fusion_metadata_method",
    "GeneratedTextTsvectorSetupRequest": ".generated_text_tsvector_setup_request",
    "GraphConnectionRequestDirection": ".graph_connection_request_direction",
    "GraphExpandRequest": ".graph_expand_request",
    "GraphExpandRequestDirection": ".graph_expand_request_direction",
    "GraphFilterColumnRequest": ".graph_filter_column_request",
    "GraphFilterColumnRequestType": ".graph_filter_column_request_type",
    "GraphLane": ".graph_lane",
    "GraphPathRequestDirection": ".graph_path_request_direction",
    "GraphRegisteredRelationshipRequest": ".graph_registered_relationship_request",
    "GraphRegisteredTableRequest": ".graph_registered_table_request",
    "GraphStart": ".graph_start",
    "GraphSystemSettingsRequestGraphOomAction": ".graph_system_settings_request_graph_oom_action",
    "GraphTableRef": ".graph_table_ref",
    "HnswRecordLimits": ".hnsw_record_limits",
    "HttpValidationError": ".http_validation_error",
    "HybridRequest": ".hybrid_request",
    "HybridRequestDirection": ".hybrid_request_direction",
    "IndexAdvisorResponse": ".index_advisor_response",
    "IndexAdvisorRow": ".index_advisor_row",
    "IndexDiagnosticsResponse": ".index_diagnostics_response",
    "IndexDiagnosticsRow": ".index_diagnostics_row",
    "IndexMemoryEstimateResponse": ".index_memory_estimate_response",
    "IndexMemoryEstimateRow": ".index_memory_estimate_row",
    "IndexStatusResponse": ".index_status_response",
    "IndexStatusRow": ".index_status_row",
    "JointFusionMetadata": ".joint_fusion_metadata",
    "JointFusionMetadataMethod": ".joint_fusion_metadata_method",
    "JointFusionWeights": ".joint_fusion_weights",
    "JointGraphLane": ".joint_graph_lane",
    "JointScoreBreakdown": ".joint_score_breakdown",
    "JointTrace": ".joint_trace",
    "JointWeights": ".joint_weights",
    "JsonbFilterPathRequest": ".jsonb_filter_path_request",
    "LexicalLane": ".lexical_lane",
    "ModelPublic": ".model_public",
    "ModelUsage": ".model_usage",
    "ModelVersionRow": ".model_version_row",
    "ModelVersionsResponse": ".model_versions_response",
    "OperationEnvelope": ".operation_envelope",
    "OperationListResponse": ".operation_list_response",
    "OptimizationStatusResponse": ".optimization_status_response",
    "OptimizationStatusRow": ".optimization_status_row",
    "PayloadMutationResponse": ".payload_mutation_response",
    "PayloadMutationResult": ".payload_mutation_result",
    "PgContextCollectionInfo": ".pg_context_collection_info",
    "PgContextCollectionInfoResponse": ".pg_context_collection_info_response",
    "PgContextCompatibilityCapabilities": ".pg_context_compatibility_capabilities",
    "PgContextCompatibilityCapabilitiesTargetVersion": ".pg_context_compatibility_capabilities_target_version",
    "PgContextScoredPoint": ".pg_context_scored_point",
    "PgContextScoredResponse": ".pg_context_scored_response",
    "PgContextVectorMetadata": ".pg_context_vector_metadata",
    "PointBatchProgress": ".point_batch_progress",
    "PointBatchResponse": ".point_batch_response",
    "PointKeysRequest": ".point_keys_request",
    "PointMapping": ".point_mapping",
    "PointMutationResponse": ".point_mutation_response",
    "PointScrollResponse": ".point_scroll_response",
    "PointStatusResponse": ".point_status_response",
    "PointStatusResponseStatus": ".point_status_response_status",
    "PolygresLibContextModelsErrorBody": ".polygres_lib_context_models_error_body",
    "PreflightBlocker": ".preflight_blocker",
    "PreflightCheck": ".preflight_check",
    "PreflightOwnership": ".preflight_ownership",
    "PreflightResponse": ".preflight_response",
    "PreflightResponseClassification": ".preflight_response_classification",
    "ProcessingMode": ".processing_mode",
    "QueryCohortStatsResponse": ".query_cohort_stats_response",
    "QueryCohortStatsRow": ".query_cohort_stats_row",
    "QueryExecutionResponse": ".query_execution_response",
    "QueryExecutionResult": ".query_execution_result",
    "QueryExecutionStatsResponse": ".query_execution_stats_response",
    "QueryExecutionStatsRow": ".query_execution_stats_row",
    "QueryExplainResponse": ".query_explain_response",
    "QueryExplainRow": ".query_explain_row",
    "RankFusionWeights": ".rank_fusion_weights",
    "RankedCollection": ".ranked_collection",
    "RankedResponse": ".ranked_response",
    "RankedResponseMode": ".ranked_response_mode",
    "RankedResponseResultsItem": ".ranked_response_results_item",
    "RawVectorSearchResponse": ".raw_vector_search_response",
    "RawVectorSearchResult": ".raw_vector_search_result",
    "RecallCheckResponse": ".recall_check_response",
    "RecallCheckResponseStatus": ".recall_check_response_status",
    "RecommendedAction": ".recommended_action",
    "Relationship": ".relationship",
    "RelationshipDirection": ".relationship_direction",
    "RowContextError": ".row_context_error",
    "RowContextReconciliationResult": ".row_context_reconciliation_result",
    "RowContextReconciliationResultStatus": ".row_context_reconciliation_result_status",
    "RowContextRequest": ".row_context_request",
    "RowValidationContext": ".row_validation_context",
    "RowWriteRequest": ".row_write_request",
    "RowWriteRequestMode": ".row_write_request_mode",
    "RowWriteResult": ".row_write_result",
    "RowWriteResultOperation": ".row_write_result_operation",
    "RowWriteResultStatus": ".row_write_result_status",
    "RowWriteValidation": ".row_write_validation",
    "RowWriteValidationOperation": ".row_write_validation_operation",
    "RuntimeCapabilities": ".runtime_capabilities",
    "TelemetryResponse": ".telemetry_response",
    "TelemetryRow": ".telemetry_row",
    "TextConfigurationCreateRequest": ".text_configuration_create_request",
    "TextConfigurationCreateRequestSearchKind": ".text_configuration_create_request_search_kind",
    "TextConfigurationCreateRequestTsvector": ".text_configuration_create_request_tsvector",
    "TextConfigurationCreateRequestTsvector_Existing": ".text_configuration_create_request_tsvector",
    "TextConfigurationCreateRequestTsvector_Generate": ".text_configuration_create_request_tsvector",
    "TextSearchRequest": ".text_search_request",
    "UsageBucket": ".usage_bucket",
    "UsageKind": ".usage_kind",
    "VacuumAdviceResponse": ".vacuum_advice_response",
    "VacuumAdviceRow": ".vacuum_advice_row",
    "ValidationError": ".validation_error",
    "ValidationErrorLocItem": ".validation_error_loc_item",
    "VectorConfigurationCreateRequestIndexKind": ".vector_configuration_create_request_index_kind",
    "VectorConfigurationCreateRequestMetric": ".vector_configuration_create_request_metric",
    "VectorConfigurationPatchRequestMetric": ".vector_configuration_patch_request_metric",
    "VectorConfigureResponse": ".vector_configure_response",
    "VerificationCheck": ".verification_check",
    "VerificationCheckStatus": ".verification_check_status",
    "VerificationResponse": ".verification_response",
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
    "AppSchemasResponsesErrorBody",
    "BulkPointKeysRequest",
    "CapabilitiesResponse",
    "CapabilitiesResponseContractVersion",
    "CapabilitiesResponseProductStatus",
    "ChangeTextOperationV1TextOperationsOperationIdActionPostRequestAction",
    "Chunking",
    "ChunkingMode",
    "CollectionAlias",
    "CollectionAliasDropResponse",
    "CollectionAliasListResponse",
    "CollectionAliasResponse",
    "CollectionCreateRequest",
    "CollectionGetResponse",
    "CollectionLimits",
    "CollectionLimitsResponse",
    "CollectionListResponse",
    "CollectionSetDefaultRequest",
    "CollectionStatusResponse",
    "CollectionStatusResponsePointReconciliationStatus",
    "CollectionStatusResponseServingStatus",
    "CollectionStatusResponseStatus",
    "CollectionUpdateRequest",
    "CollectionVectorsResponse",
    "ContextCollection",
    "ContextCollectionPointReconciliationStatus",
    "ContextCollectionStatus",
    "ContextCollectionVector",
    "ContextCollectionVectorIndexStatus",
    "ContextCollectionVectorVectorTypeOwner",
    "ContextDiagnosticCheckStatus",
    "ContextDiagnosticStatus",
    "ContextErrorBody",
    "ContextErrorEnvelope",
    "ContextFilterKind",
    "ContextGraphDirection",
    "ContextGraphHybridResult",
    "ContextGraphHybridResultMode",
    "ContextGraphHybridResultScoreKind",
    "ContextIndexKind",
    "ContextIndexStatus",
    "ContextJointResponse",
    "ContextJointResponseMode",
    "ContextJointResult",
    "ContextJointResultScoreKind",
    "ContextLane",
    "ContextMetric",
    "ContextOnboardingCandidate",
    "ContextOnboardingResponse",
    "ContextOnboardingResponseStatus",
    "ContextOnboardingStatus",
    "ContextOperation",
    "ContextOperationFailure",
    "ContextOperationKind",
    "ContextOperationStatus",
    "ContextPointDiscoveryRequest",
    "ContextPointReconciliationStatus",
    "ContextQueryPlan",
    "ContextQueryPlanKind",
    "ContextQueryPlanVector",
    "ContextRankedMode",
    "ContextRecallStatus",
    "ContextRecommendedAction",
    "ContextScoreKind",
    "ContextSearchResult",
    "ContextSearchResultScoreKind",
    "ContextServingStatus",
    "ContextSourceClassification",
    "ContextSourceIdentity",
    "ContextSourceMode",
    "ContextSourceRequest",
    "ContextSourceRequestSourceKeyColumn",
    "ContextTextHybridResult",
    "ContextTextHybridResultScoreKind",
    "ContextVectorRequest",
    "ContextVerificationCheckStatus",
    "ContextWarning",
    "ContextWarningDetailsValue",
    "CountResponse",
    "DeletionPlan",
    "DiagnosticCheck",
    "DiagnosticCheckStatus",
    "DiagnosticsResponse",
    "DiagnosticsResponseOverallStatus",
    "DiscoveryCandidate",
    "DiscoveryCandidateClassification",
    "DiscoveryColumn",
    "DiscoveryReason",
    "DiscoveryResponse",
    "DiscoverySource",
    "DiscoveryVector",
    "EmbeddingChunkingRecovery",
    "EmbeddingChunkingSample",
    "EmbeddingConfiguration",
    "EmbeddingConfigurationCreate",
    "EmbeddingConfigurationSettings",
    "EmbeddingIssue",
    "EmbeddingIssueAction",
    "EmbeddingIssueReason",
    "EmbeddingIssueRow",
    "EmbeddingIssueRowReason",
    "EmbeddingIssueRows",
    "EmbeddingIssueState",
    "EmbeddingMigrationRow",
    "EmbeddingMigrationsResponse",
    "EmbeddingPreview",
    "EmbeddingProgress",
    "EmbeddingStatus",
    "EmbeddingUsage",
    "EmbeddingUsagePeriodKind",
    "EmptyRequest",
    "EntityRef",
    "ErrorEnvelope",
    "ExistingTextTsvectorSetupRequest",
    "FacetValue",
    "FacetsResponse",
    "FilterListResponse",
    "FilterRegistration",
    "FusionMetadata",
    "FusionMetadataMethod",
    "GeneratedTextTsvectorSetupRequest",
    "GraphConnectionRequestDirection",
    "GraphExpandRequest",
    "GraphExpandRequestDirection",
    "GraphFilterColumnRequest",
    "GraphFilterColumnRequestType",
    "GraphLane",
    "GraphPathRequestDirection",
    "GraphRegisteredRelationshipRequest",
    "GraphRegisteredTableRequest",
    "GraphStart",
    "GraphSystemSettingsRequestGraphOomAction",
    "GraphTableRef",
    "HnswRecordLimits",
    "HttpValidationError",
    "HybridRequest",
    "HybridRequestDirection",
    "IndexAdvisorResponse",
    "IndexAdvisorRow",
    "IndexDiagnosticsResponse",
    "IndexDiagnosticsRow",
    "IndexMemoryEstimateResponse",
    "IndexMemoryEstimateRow",
    "IndexStatusResponse",
    "IndexStatusRow",
    "JointFusionMetadata",
    "JointFusionMetadataMethod",
    "JointFusionWeights",
    "JointGraphLane",
    "JointScoreBreakdown",
    "JointTrace",
    "JointWeights",
    "JsonbFilterPathRequest",
    "LexicalLane",
    "ModelPublic",
    "ModelUsage",
    "ModelVersionRow",
    "ModelVersionsResponse",
    "OperationEnvelope",
    "OperationListResponse",
    "OptimizationStatusResponse",
    "OptimizationStatusRow",
    "PayloadMutationResponse",
    "PayloadMutationResult",
    "PgContextCollectionInfo",
    "PgContextCollectionInfoResponse",
    "PgContextCompatibilityCapabilities",
    "PgContextCompatibilityCapabilitiesTargetVersion",
    "PgContextScoredPoint",
    "PgContextScoredResponse",
    "PgContextVectorMetadata",
    "PointBatchProgress",
    "PointBatchResponse",
    "PointKeysRequest",
    "PointMapping",
    "PointMutationResponse",
    "PointScrollResponse",
    "PointStatusResponse",
    "PointStatusResponseStatus",
    "PolygresLibContextModelsErrorBody",
    "PreflightBlocker",
    "PreflightCheck",
    "PreflightOwnership",
    "PreflightResponse",
    "PreflightResponseClassification",
    "ProcessingMode",
    "QueryCohortStatsResponse",
    "QueryCohortStatsRow",
    "QueryExecutionResponse",
    "QueryExecutionResult",
    "QueryExecutionStatsResponse",
    "QueryExecutionStatsRow",
    "QueryExplainResponse",
    "QueryExplainRow",
    "RankFusionWeights",
    "RankedCollection",
    "RankedResponse",
    "RankedResponseMode",
    "RankedResponseResultsItem",
    "RawVectorSearchResponse",
    "RawVectorSearchResult",
    "RecallCheckResponse",
    "RecallCheckResponseStatus",
    "RecommendedAction",
    "Relationship",
    "RelationshipDirection",
    "RowContextError",
    "RowContextReconciliationResult",
    "RowContextReconciliationResultStatus",
    "RowContextRequest",
    "RowValidationContext",
    "RowWriteRequest",
    "RowWriteRequestMode",
    "RowWriteResult",
    "RowWriteResultOperation",
    "RowWriteResultStatus",
    "RowWriteValidation",
    "RowWriteValidationOperation",
    "RuntimeCapabilities",
    "TelemetryResponse",
    "TelemetryRow",
    "TextConfigurationCreateRequest",
    "TextConfigurationCreateRequestSearchKind",
    "TextConfigurationCreateRequestTsvector",
    "TextConfigurationCreateRequestTsvector_Existing",
    "TextConfigurationCreateRequestTsvector_Generate",
    "TextSearchRequest",
    "UsageBucket",
    "UsageKind",
    "VacuumAdviceResponse",
    "VacuumAdviceRow",
    "ValidationError",
    "ValidationErrorLocItem",
    "VectorConfigurationCreateRequestIndexKind",
    "VectorConfigurationCreateRequestMetric",
    "VectorConfigurationPatchRequestMetric",
    "VectorConfigureResponse",
    "VerificationCheck",
    "VerificationCheckStatus",
    "VerificationResponse",
]
