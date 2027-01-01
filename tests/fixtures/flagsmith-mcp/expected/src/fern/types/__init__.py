



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .action_type_enum import ActionTypeEnum
    from .activation import Activation
    from .amplitude_configuration import AmplitudeConfiguration
    from .audit_log_list import AuditLogList
    from .audit_log_retrieve import AuditLogRetrieve
    from .audit_log_retrieve_change_details_item import AuditLogRetrieveChangeDetailsItem
    from .audit_log_retrieve_change_details_item_new import AuditLogRetrieveChangeDetailsItemNew
    from .audit_log_retrieve_change_details_item_old import AuditLogRetrieveChangeDetailsItemOld
    from .base_edge_identity_feature_state import BaseEdgeIdentityFeatureState
    from .base_edge_identity_feature_state_feature_state_value import BaseEdgeIdentityFeatureStateFeatureStateValue
    from .base_url_enum import BaseUrlEnum
    from .billing_status_enum import BillingStatusEnum
    from .blank_enum import BlankEnum
    from .change_request_approval import ChangeRequestApproval
    from .change_request_create import ChangeRequestCreate
    from .change_request_group_assignment import ChangeRequestGroupAssignment
    from .change_request_list import ChangeRequestList
    from .change_request_retrieve import ChangeRequestRetrieve
    from .change_request_segment import ChangeRequestSegment
    from .change_request_update import ChangeRequestUpdate
    from .change_type_enum import ChangeTypeEnum
    from .clone_environment import CloneEnvironment
    from .clone_segment import CloneSegment
    from .code_reference_detail import CodeReferenceDetail
    from .code_reference_submit import CodeReferenceSubmit
    from .condition import Condition
    from .condition_operator_enum import ConditionOperatorEnum
    from .conflict import Conflict
    from .content_type import ContentType
    from .create_change_request_feature_state import CreateChangeRequestFeatureState
    from .create_feature import CreateFeature
    from .create_feature_export import CreateFeatureExport
    from .create_feature_health_provider import CreateFeatureHealthProvider
    from .create_launch_darkly_import_request import CreateLaunchDarklyImportRequest
    from .create_update_environment import CreateUpdateEnvironment
    from .create_update_user_environment_permission import CreateUpdateUserEnvironmentPermission
    from .create_update_user_permission_group_environment_permission import (
        CreateUpdateUserPermissionGroupEnvironmentPermission,
    )
    from .create_update_user_permission_group_project_permission import CreateUpdateUserPermissionGroupProjectPermission
    from .create_update_user_project_permission import CreateUpdateUserProjectPermission
    from .custom_create_segment_override_feature_segment import CustomCreateSegmentOverrideFeatureSegment
    from .custom_create_segment_override_feature_state import CustomCreateSegmentOverrideFeatureState
    from .custom_environment_feature_version_feature_state import CustomEnvironmentFeatureVersionFeatureState
    from .custom_token import CustomToken
    from .custom_user_create import CustomUserCreate
    from .custom_user_create_sign_up_type import CustomUserCreateSignUpType
    from .data_dog_configuration import DataDogConfiguration
    from .delete_all_trait_keys import DeleteAllTraitKeys
    from .delete_segment_override import DeleteSegmentOverride
    from .derived_from import DerivedFrom
    from .detailed_permissions import DetailedPermissions
    from .django_attribute_name_enum import DjangoAttributeNameEnum
    from .dynatrace_configuration import DynatraceConfiguration
    from .edge_identity import EdgeIdentity
    from .edge_identity_feature_state import EdgeIdentityFeatureState
    from .edge_identity_feature_state_feature_state_value import EdgeIdentityFeatureStateFeatureStateValue
    from .edge_identity_source_identity_request import EdgeIdentitySourceIdentityRequest
    from .edge_identity_traits import EdgeIdentityTraits
    from .edge_identity_update import EdgeIdentityUpdate
    from .edge_identity_with_identifier_feature_state_request_body import (
        EdgeIdentityWithIdentifierFeatureStateRequestBody,
    )
    from .edge_identity_with_identifier_feature_state_request_body_feature import (
        EdgeIdentityWithIdentifierFeatureStateRequestBodyFeature,
    )
    from .edge_identity_with_identifier_feature_state_request_body_feature_state_value import (
        EdgeIdentityWithIdentifierFeatureStateRequestBodyFeatureStateValue,
    )
    from .edge_multivariate_feature_state_value import EdgeMultivariateFeatureStateValue
    from .edge_v2migration_status_enum import EdgeV2MigrationStatusEnum
    from .environment_api_key import EnvironmentApiKey
    from .environment_default import EnvironmentDefault
    from .environment_feature_version import EnvironmentFeatureVersion
    from .environment_feature_version_change_request import EnvironmentFeatureVersionChangeRequest
    from .environment_feature_version_create import EnvironmentFeatureVersionCreate
    from .environment_feature_version_publish import EnvironmentFeatureVersionPublish
    from .environment_feature_version_retrieve import EnvironmentFeatureVersionRetrieve
    from .environment_metrics import EnvironmentMetrics
    from .environment_retrieve_serializer_with_metadata import EnvironmentRetrieveSerializerWithMetadata
    from .environment_serializer_light import EnvironmentSerializerLight
    from .environment_serializer_with_metadata import EnvironmentSerializerWithMetadata
    from .error import Error
    from .experiment_results import ExperimentResults
    from .experiment_statistics import ExperimentStatistics
    from .experiment_variant_result import ExperimentVariantResult
    from .feature_evaluation_data import FeatureEvaluationData
    from .feature_export import FeatureExport
    from .feature_external_resource import FeatureExternalResource
    from .feature_external_resource_type_enum import FeatureExternalResourceTypeEnum
    from .feature_flag_code_references_repository_count import FeatureFlagCodeReferencesRepositoryCount
    from .feature_flag_code_references_repository_summary import FeatureFlagCodeReferencesRepositorySummary
    from .feature_flag_code_references_scan import FeatureFlagCodeReferencesScan
    from .feature_group_owner_input import FeatureGroupOwnerInput
    from .feature_health_event import FeatureHealthEvent
    from .feature_health_event_reason import FeatureHealthEventReason
    from .feature_health_event_reason_text_block import FeatureHealthEventReasonTextBlock
    from .feature_health_event_reason_url_block import FeatureHealthEventReasonUrlBlock
    from .feature_health_event_type_enum import FeatureHealthEventTypeEnum
    from .feature_health_provider import FeatureHealthProvider
    from .feature_identifier import FeatureIdentifier
    from .feature_import import FeatureImport
    from .feature_import_strategy_enum import FeatureImportStrategyEnum
    from .feature_import_upload import FeatureImportUpload
    from .feature_import_upload_strategy_enum import FeatureImportUploadStrategyEnum
    from .feature_influx_data import FeatureInfluxData
    from .feature_mv_options_values_response import FeatureMvOptionsValuesResponse
    from .feature_mv_options_values_response_control_value import FeatureMvOptionsValuesResponseControlValue
    from .feature_owner_input import FeatureOwnerInput
    from .feature_segment_change_priorities import FeatureSegmentChangePriorities
    from .feature_segment_create import FeatureSegmentCreate
    from .feature_segment_list import FeatureSegmentList
    from .feature_state_serializer_basic import FeatureStateSerializerBasic
    from .feature_state_serializer_basic_feature_state_value import FeatureStateSerializerBasicFeatureStateValue
    from .feature_state_serializer_create import FeatureStateSerializerCreate
    from .feature_state_serializer_small import FeatureStateSerializerSmall
    from .feature_state_serializer_small_feature_state_value import FeatureStateSerializerSmallFeatureStateValue
    from .feature_state_serializer_with_identity import FeatureStateSerializerWithIdentity
    from .feature_state_serializer_with_identity_feature_state_value import (
        FeatureStateSerializerWithIdentityFeatureStateValue,
    )
    from .feature_state_value import FeatureStateValue
    from .feature_state_value_type import FeatureStateValueType
    from .feature_update_segment_data import FeatureUpdateSegmentData
    from .feature_value import FeatureValue
    from .feature_value_type_enum import FeatureValueTypeEnum
    from .get_edge_identity_overrides import GetEdgeIdentityOverrides
    from .get_edge_identity_overrides_result import GetEdgeIdentityOverridesResult
    from .get_hosted_page_for_subscription_upgrade import GetHostedPageForSubscriptionUpgrade
    from .github_configuration import GithubConfiguration
    from .github_login import GithubLogin
    from .github_login_sign_up_type import GithubLoginSignUpType
    from .github_repository import GithubRepository
    from .google_login import GoogleLogin
    from .google_login_sign_up_type import GoogleLoginSignUpType
    from .grafana_organisation_configuration import GrafanaOrganisationConfiguration
    from .grafana_project_configuration import GrafanaProjectConfiguration
    from .group import Group
    from .group_role import GroupRole
    from .heap_configuration import HeapConfiguration
    from .identifier_only_identity import IdentifierOnlyIdentity
    from .identity import Identity
    from .identity_all_feature_states import IdentityAllFeatureStates
    from .identity_all_feature_states_feature import IdentityAllFeatureStatesFeature
    from .identity_all_feature_states_feature_state_value import IdentityAllFeatureStatesFeatureStateValue
    from .identity_all_feature_states_mv_feature_option import IdentityAllFeatureStatesMvFeatureOption
    from .identity_all_feature_states_mv_feature_option_value import IdentityAllFeatureStatesMvFeatureOptionValue
    from .identity_all_feature_states_mv_feature_state_value import IdentityAllFeatureStatesMvFeatureStateValue
    from .identity_all_feature_states_segment import IdentityAllFeatureStatesSegment
    from .identity_source_identity_request import IdentitySourceIdentityRequest
    from .increment_trait_value import IncrementTraitValue
    from .influx_data import InfluxData
    from .invite import Invite
    from .invite_link import InviteLink
    from .invite_list import InviteList
    from .labels import Labels
    from .launch_darkly_import_request import LaunchDarklyImportRequest
    from .launch_darkly_import_request_status import LaunchDarklyImportRequestStatus
    from .launch_darkly_import_request_status_result import LaunchDarklyImportRequestStatusResult
    from .list_feature import ListFeature
    from .list_user_environment_permission import ListUserEnvironmentPermission
    from .list_user_permission_group import ListUserPermissionGroup
    from .list_user_permission_group_environment_permission import ListUserPermissionGroupEnvironmentPermission
    from .list_user_permission_group_membership import ListUserPermissionGroupMembership
    from .list_user_permission_group_project_permission import ListUserPermissionGroupProjectPermission
    from .list_user_project_permission import ListUserProjectPermission
    from .master_api_key import MasterApiKey
    from .master_api_key_role import MasterApiKeyRole
    from .meta_data_model_field import MetaDataModelField
    from .metadata import Metadata
    from .metadata_field import MetadataField
    from .metadata_field_type_enum import MetadataFieldTypeEnum
    from .metadata_model_field_nested import MetadataModelFieldNested
    from .metadata_model_field_requirement import MetadataModelFieldRequirement
    from .metric_item import MetricItem
    from .mixpanel_configuration import MixpanelConfiguration
    from .monitoring import Monitoring
    from .multi_invites import MultiInvites
    from .multivariate_feature_option import MultivariateFeatureOption
    from .multivariate_feature_option_type import MultivariateFeatureOptionType
    from .multivariate_feature_state_value import MultivariateFeatureStateValue
    from .multivariate_option_values import MultivariateOptionValues
    from .multivariate_option_values_value import MultivariateOptionValuesValue
    from .name_enum import NameEnum
    from .nested_multivariate_feature_option import NestedMultivariateFeatureOption
    from .nested_multivariate_feature_option_type import NestedMultivariateFeatureOptionType
    from .nested_segment_rule import NestedSegmentRule
    from .new_relic_configuration import NewRelicConfiguration
    from .null_enum import NullEnum
    from .organisation_api_usage_notification import OrganisationApiUsageNotification
    from .organisation_serializer_basic import OrganisationSerializerBasic
    from .organisation_serializer_full import OrganisationSerializerFull
    from .organisation_webhook import OrganisationWebhook
    from .paginated_audit_log_list_list import PaginatedAuditLogListList
    from .paginated_content_type_list import PaginatedContentTypeList
    from .paginated_edge_identity_list import PaginatedEdgeIdentityList
    from .paginated_edge_identity_traits_list import PaginatedEdgeIdentityTraitsList
    from .paginated_environment_feature_version_list import PaginatedEnvironmentFeatureVersionList
    from .paginated_environment_metrics_list import PaginatedEnvironmentMetricsList
    from .paginated_environment_serializer_with_metadata_list import PaginatedEnvironmentSerializerWithMetadataList
    from .paginated_feature_export_list import PaginatedFeatureExportList
    from .paginated_feature_external_resource_list import PaginatedFeatureExternalResourceList
    from .paginated_feature_import_list import PaginatedFeatureImportList
    from .paginated_feature_segment_list_list import PaginatedFeatureSegmentListList
    from .paginated_feature_state_serializer_with_identity_list import PaginatedFeatureStateSerializerWithIdentityList
    from .paginated_github_configuration_list import PaginatedGithubConfigurationList
    from .paginated_github_repository_list import PaginatedGithubRepositoryList
    from .paginated_group_role_list import PaginatedGroupRoleList
    from .paginated_identity_all_feature_states_list import PaginatedIdentityAllFeatureStatesList
    from .paginated_identity_list import PaginatedIdentityList
    from .paginated_invite_list_list import PaginatedInviteListList
    from .paginated_list_feature_list import PaginatedListFeatureList
    from .paginated_list_user_permission_group_list import PaginatedListUserPermissionGroupList
    from .paginated_master_api_key_list import PaginatedMasterApiKeyList
    from .paginated_master_api_key_role_list import PaginatedMasterApiKeyRoleList
    from .paginated_meta_data_model_field_list import PaginatedMetaDataModelFieldList
    from .paginated_metadata_field_list import PaginatedMetadataFieldList
    from .paginated_multivariate_feature_option_list import PaginatedMultivariateFeatureOptionList
    from .paginated_organisation_api_usage_notification_list import PaginatedOrganisationApiUsageNotificationList
    from .paginated_organisation_serializer_full_list import PaginatedOrganisationSerializerFullList
    from .paginated_organisation_webhook_list import PaginatedOrganisationWebhookList
    from .paginated_permission_model_list import PaginatedPermissionModelList
    from .paginated_project_change_request_list_list import PaginatedProjectChangeRequestListList
    from .paginated_release_pipeline_list import PaginatedReleasePipelineList
    from .paginated_role_environment_permission_list import PaginatedRoleEnvironmentPermissionList
    from .paginated_role_list import PaginatedRoleList
    from .paginated_role_organisation_permisssion_list import PaginatedRoleOrganisationPermisssionList
    from .paginated_role_project_permission_list import PaginatedRoleProjectPermissionList
    from .paginated_saml_attribute_mapping_list import PaginatedSamlAttributeMappingList
    from .paginated_saml_configuration_list import PaginatedSamlConfigurationList
    from .paginated_segment_list import PaginatedSegmentList
    from .paginated_tag_list import PaginatedTagList
    from .paginated_trait_list import PaginatedTraitList
    from .paginated_user_list import PaginatedUserList
    from .paginated_user_role_list import PaginatedUserRoleList
    from .paginated_writable_nested_feature_state_list import PaginatedWritableNestedFeatureStateList
    from .password_reset_confirm_retype import PasswordResetConfirmRetype
    from .patched_amplitude_configuration import PatchedAmplitudeConfiguration
    from .patched_change_request_update import PatchedChangeRequestUpdate
    from .patched_create_update_environment import PatchedCreateUpdateEnvironment
    from .patched_create_update_user_environment_permission import PatchedCreateUpdateUserEnvironmentPermission
    from .patched_create_update_user_permission_group_environment_permission import (
        PatchedCreateUpdateUserPermissionGroupEnvironmentPermission,
    )
    from .patched_create_update_user_permission_group_project_permission import (
        PatchedCreateUpdateUserPermissionGroupProjectPermission,
    )
    from .patched_create_update_user_project_permission import PatchedCreateUpdateUserProjectPermission
    from .patched_custom_environment_feature_version_feature_state import (
        PatchedCustomEnvironmentFeatureVersionFeatureState,
    )
    from .patched_data_dog_configuration import PatchedDataDogConfiguration
    from .patched_dynatrace_configuration import PatchedDynatraceConfiguration
    from .patched_edge_identity_update import PatchedEdgeIdentityUpdate
    from .patched_environment_api_key import PatchedEnvironmentApiKey
    from .patched_feature_external_resource import PatchedFeatureExternalResource
    from .patched_feature_segment_create import PatchedFeatureSegmentCreate
    from .patched_feature_state_serializer_create import PatchedFeatureStateSerializerCreate
    from .patched_github_configuration import PatchedGithubConfiguration
    from .patched_github_repository import PatchedGithubRepository
    from .patched_grafana_organisation_configuration import PatchedGrafanaOrganisationConfiguration
    from .patched_grafana_project_configuration import PatchedGrafanaProjectConfiguration
    from .patched_group_role import PatchedGroupRole
    from .patched_heap_configuration import PatchedHeapConfiguration
    from .patched_identity import PatchedIdentity
    from .patched_list_user_permission_group import PatchedListUserPermissionGroup
    from .patched_master_api_key import PatchedMasterApiKey
    from .patched_master_api_key_role import PatchedMasterApiKeyRole
    from .patched_meta_data_model_field import PatchedMetaDataModelField
    from .patched_metadata_field import PatchedMetadataField
    from .patched_mixpanel_configuration import PatchedMixpanelConfiguration
    from .patched_multivariate_feature_option import PatchedMultivariateFeatureOption
    from .patched_multivariate_feature_option_type import PatchedMultivariateFeatureOptionType
    from .patched_new_relic_configuration import PatchedNewRelicConfiguration
    from .patched_organisation_serializer_full import PatchedOrganisationSerializerFull
    from .patched_organisation_webhook import PatchedOrganisationWebhook
    from .patched_project_change_request import PatchedProjectChangeRequest
    from .patched_project_update import PatchedProjectUpdate
    from .patched_release_pipeline import PatchedReleasePipeline
    from .patched_role import PatchedRole
    from .patched_role_environment_permission import PatchedRoleEnvironmentPermission
    from .patched_role_organisation_permisssion import PatchedRoleOrganisationPermisssion
    from .patched_role_project_permission import PatchedRoleProjectPermission
    from .patched_rudderstack_configuration import PatchedRudderstackConfiguration
    from .patched_saml_attribute_mapping import PatchedSamlAttributeMapping
    from .patched_saml_configuration import PatchedSamlConfiguration
    from .patched_saml_current_user import PatchedSamlCurrentUser
    from .patched_saml_current_user_sign_up_type import PatchedSamlCurrentUserSignUpType
    from .patched_segment import PatchedSegment
    from .patched_segment_configuration import PatchedSegmentConfiguration
    from .patched_sentry_change_tracking_configuration import PatchedSentryChangeTrackingConfiguration
    from .patched_slack_environment import PatchedSlackEnvironment
    from .patched_tag import PatchedTag
    from .patched_trait import PatchedTrait
    from .patched_trait_value_type import PatchedTraitValueType
    from .patched_update_feature import PatchedUpdateFeature
    from .patched_user import PatchedUser
    from .patched_user_organisation_permission_update_create import PatchedUserOrganisationPermissionUpdateCreate
    from .patched_user_permission_group_organisation_permission_update_create import (
        PatchedUserPermissionGroupOrganisationPermissionUpdateCreate,
    )
    from .patched_user_role import PatchedUserRole
    from .patched_user_sign_up_type import PatchedUserSignUpType
    from .patched_webhook import PatchedWebhook
    from .patched_webhook_configuration import PatchedWebhookConfiguration
    from .patched_writable_nested_feature_state import PatchedWritableNestedFeatureState
    from .payment_method_enum import PaymentMethodEnum
    from .payment_source_enum import PaymentSourceEnum
    from .permission_model import PermissionModel
    from .permission_role import PermissionRole
    from .permissions_tag_based_permission import PermissionsTagBasedPermission
    from .pipeline_stage import PipelineStage
    from .portal_url import PortalUrl
    from .project_change_request import ProjectChangeRequest
    from .project_change_request_list import ProjectChangeRequestList
    from .project_change_request_retrieve import ProjectChangeRequestRetrieve
    from .project_create import ProjectCreate
    from .project_feature import ProjectFeature
    from .project_feature_type import ProjectFeatureType
    from .project_list import ProjectList
    from .project_retrieve import ProjectRetrieve
    from .project_update import ProjectUpdate
    from .release_pipeline import ReleasePipeline
    from .release_pipeline_detail import ReleasePipelineDetail
    from .result_enum import ResultEnum
    from .role import Role
    from .role_enum import RoleEnum
    from .role_environment_permission import RoleEnvironmentPermission
    from .role_organisation_permisssion import RoleOrganisationPermisssion
    from .role_project_permission import RoleProjectPermission
    from .rudderstack_configuration import RudderstackConfiguration
    from .saml_attribute_mapping import SamlAttributeMapping
    from .saml_configuration import SamlConfiguration
    from .saml_current_user import SamlCurrentUser
    from .saml_current_user_sign_up_type import SamlCurrentUserSignUpType
    from .saml_login import SamlLogin
    from .saml_request import SamlRequest
    from .saml_request_headers import SamlRequestHeaders
    from .saml_user_token import SamlUserToken
    from .scope import Scope
    from .sdk_analytics_flags import SdkAnalyticsFlags
    from .sdk_analytics_flags_serializer_detail import SdkAnalyticsFlagsSerializerDetail
    from .sdk_bulk_create_update_trait import SdkBulkCreateUpdateTrait
    from .sdk_bulk_create_update_trait_trait_value import SdkBulkCreateUpdateTraitTraitValue
    from .sdk_create_update_trait import SdkCreateUpdateTrait
    from .sdk_create_update_trait_trait_value import SdkCreateUpdateTraitTraitValue
    from .segment import Segment
    from .segment_associated_feature_state import SegmentAssociatedFeatureState
    from .segment_configuration import SegmentConfiguration
    from .segment_identifier import SegmentIdentifier
    from .segment_override import SegmentOverride
    from .segment_rule import SegmentRule
    from .segment_rule_type_enum import SegmentRuleTypeEnum
    from .self_hosted_onboarding_support_send_request import SelfHostedOnboardingSupportSendRequest
    from .send_email_reset import SendEmailReset
    from .sentry_change_tracking_configuration import SentryChangeTrackingConfiguration
    from .set_password_retype import SetPasswordRetype
    from .set_username import SetUsername
    from .sign_up_type_enum import SignUpTypeEnum
    from .slack_channel import SlackChannel
    from .slack_channel_list import SlackChannelList
    from .slack_environment import SlackEnvironment
    from .stage_action import StageAction
    from .stage_trigger import StageTrigger
    from .status_enum import StatusEnum
    from .subscription import Subscription
    from .subscription_billing_status import SubscriptionBillingStatus
    from .subscription_details import SubscriptionDetails
    from .subscription_details_payment_source import SubscriptionDetailsPaymentSource
    from .subscription_payment_method import SubscriptionPaymentMethod
    from .tag import Tag
    from .tag_based_permission import TagBasedPermission
    from .tag_type_enum import TagTypeEnum
    from .telemetry import Telemetry
    from .test_webhook import TestWebhook
    from .test_webhook_error_response import TestWebhookErrorResponse
    from .test_webhook_success_response import TestWebhookSuccessResponse
    from .token_create import TokenCreate
    from .trait import Trait
    from .trait_keys import TraitKeys
    from .trait_value_type import TraitValueType
    from .trigger_type_enum import TriggerTypeEnum
    from .type975enum import Type975Enum
    from .type_d77enum import TypeD77Enum
    from .update_change_request_feature_state import UpdateChangeRequestFeatureState
    from .update_feature import UpdateFeature
    from .update_flag import UpdateFlag
    from .update_flag_v2 import UpdateFlagV2
    from .update_subscription import UpdateSubscription
    from .usage_data import UsageData
    from .usage_total_count import UsageTotalCount
    from .user import User
    from .user_detailed_permissions import UserDetailedPermissions
    from .user_id import UserId
    from .user_ids import UserIds
    from .user_list import UserList
    from .user_object_permissions import UserObjectPermissions
    from .user_organisation import UserOrganisation
    from .user_organisation_permission_list import UserOrganisationPermissionList
    from .user_organisation_permission_update_create import UserOrganisationPermissionUpdateCreate
    from .user_permission_group import UserPermissionGroup
    from .user_permission_group_membership import UserPermissionGroupMembership
    from .user_permission_group_organisation_permission_list import UserPermissionGroupOrganisationPermissionList
    from .user_permission_group_organisation_permission_update_create import (
        UserPermissionGroupOrganisationPermissionUpdateCreate,
    )
    from .user_permission_group_serializer_detail import UserPermissionGroupSerializerDetail
    from .user_permission_group_summary import UserPermissionGroupSummary
    from .user_role import UserRole
    from .user_sign_up_type import UserSignUpType
    from .username_reset_confirm import UsernameResetConfirm
    from .utm_data import UtmData
    from .v1environment_document_response import V1EnvironmentDocumentResponse
    from .v1environment_document_response_feature import V1EnvironmentDocumentResponseFeature
    from .v1environment_document_response_feature_segment import V1EnvironmentDocumentResponseFeatureSegment
    from .v1environment_document_response_feature_state import V1EnvironmentDocumentResponseFeatureState
    from .v1environment_document_response_feature_state_feature_state_value import (
        V1EnvironmentDocumentResponseFeatureStateFeatureStateValue,
    )
    from .v1environment_document_response_identity_override import V1EnvironmentDocumentResponseIdentityOverride
    from .v1environment_document_response_multivariate_feature_option import (
        V1EnvironmentDocumentResponseMultivariateFeatureOption,
    )
    from .v1environment_document_response_multivariate_feature_state_value import (
        V1EnvironmentDocumentResponseMultivariateFeatureStateValue,
    )
    from .v1environment_document_response_project import V1EnvironmentDocumentResponseProject
    from .v1environment_document_response_segment import V1EnvironmentDocumentResponseSegment
    from .v1environment_document_response_segment_condition import V1EnvironmentDocumentResponseSegmentCondition
    from .v1environment_document_response_segment_condition_operator_enum import (
        V1EnvironmentDocumentResponseSegmentConditionOperatorEnum,
    )
    from .v1environment_document_response_segment_rule import V1EnvironmentDocumentResponseSegmentRule
    from .v1environment_document_response_segment_rule_type_enum import V1EnvironmentDocumentResponseSegmentRuleTypeEnum
    from .v1identities_request import V1IdentitiesRequest
    from .v1identities_request_trait_input import V1IdentitiesRequestTraitInput
    from .v1identities_request_trait_input_trait_value import V1IdentitiesRequestTraitInputTraitValue
    from .v1identities_response import V1IdentitiesResponse
    from .v1identities_response_feature import V1IdentitiesResponseFeature
    from .v1identities_response_trait import V1IdentitiesResponseTrait
    from .v1identities_response_trait_trait_value import V1IdentitiesResponseTraitTraitValue
    from .v1identities_response_v1flag import V1IdentitiesResponseV1Flag
    from .v1identities_response_v1flag_feature_state_value import V1IdentitiesResponseV1FlagFeatureStateValue
    from .value_type_enum import ValueTypeEnum
    from .vcs_provider_enum import VcsProviderEnum
    from .version_change_set import VersionChangeSet
    from .webhook import Webhook
    from .webhook_configuration import WebhookConfiguration
    from .webhook_scope_type_enum import WebhookScopeTypeEnum
    from .workflows_error import WorkflowsError
    from .writable_nested_feature_state import WritableNestedFeatureState
_dynamic_imports: typing.Dict[str, str] = {
    "ActionTypeEnum": ".action_type_enum",
    "Activation": ".activation",
    "AmplitudeConfiguration": ".amplitude_configuration",
    "AuditLogList": ".audit_log_list",
    "AuditLogRetrieve": ".audit_log_retrieve",
    "AuditLogRetrieveChangeDetailsItem": ".audit_log_retrieve_change_details_item",
    "AuditLogRetrieveChangeDetailsItemNew": ".audit_log_retrieve_change_details_item_new",
    "AuditLogRetrieveChangeDetailsItemOld": ".audit_log_retrieve_change_details_item_old",
    "BaseEdgeIdentityFeatureState": ".base_edge_identity_feature_state",
    "BaseEdgeIdentityFeatureStateFeatureStateValue": ".base_edge_identity_feature_state_feature_state_value",
    "BaseUrlEnum": ".base_url_enum",
    "BillingStatusEnum": ".billing_status_enum",
    "BlankEnum": ".blank_enum",
    "ChangeRequestApproval": ".change_request_approval",
    "ChangeRequestCreate": ".change_request_create",
    "ChangeRequestGroupAssignment": ".change_request_group_assignment",
    "ChangeRequestList": ".change_request_list",
    "ChangeRequestRetrieve": ".change_request_retrieve",
    "ChangeRequestSegment": ".change_request_segment",
    "ChangeRequestUpdate": ".change_request_update",
    "ChangeTypeEnum": ".change_type_enum",
    "CloneEnvironment": ".clone_environment",
    "CloneSegment": ".clone_segment",
    "CodeReferenceDetail": ".code_reference_detail",
    "CodeReferenceSubmit": ".code_reference_submit",
    "Condition": ".condition",
    "ConditionOperatorEnum": ".condition_operator_enum",
    "Conflict": ".conflict",
    "ContentType": ".content_type",
    "CreateChangeRequestFeatureState": ".create_change_request_feature_state",
    "CreateFeature": ".create_feature",
    "CreateFeatureExport": ".create_feature_export",
    "CreateFeatureHealthProvider": ".create_feature_health_provider",
    "CreateLaunchDarklyImportRequest": ".create_launch_darkly_import_request",
    "CreateUpdateEnvironment": ".create_update_environment",
    "CreateUpdateUserEnvironmentPermission": ".create_update_user_environment_permission",
    "CreateUpdateUserPermissionGroupEnvironmentPermission": ".create_update_user_permission_group_environment_permission",
    "CreateUpdateUserPermissionGroupProjectPermission": ".create_update_user_permission_group_project_permission",
    "CreateUpdateUserProjectPermission": ".create_update_user_project_permission",
    "CustomCreateSegmentOverrideFeatureSegment": ".custom_create_segment_override_feature_segment",
    "CustomCreateSegmentOverrideFeatureState": ".custom_create_segment_override_feature_state",
    "CustomEnvironmentFeatureVersionFeatureState": ".custom_environment_feature_version_feature_state",
    "CustomToken": ".custom_token",
    "CustomUserCreate": ".custom_user_create",
    "CustomUserCreateSignUpType": ".custom_user_create_sign_up_type",
    "DataDogConfiguration": ".data_dog_configuration",
    "DeleteAllTraitKeys": ".delete_all_trait_keys",
    "DeleteSegmentOverride": ".delete_segment_override",
    "DerivedFrom": ".derived_from",
    "DetailedPermissions": ".detailed_permissions",
    "DjangoAttributeNameEnum": ".django_attribute_name_enum",
    "DynatraceConfiguration": ".dynatrace_configuration",
    "EdgeIdentity": ".edge_identity",
    "EdgeIdentityFeatureState": ".edge_identity_feature_state",
    "EdgeIdentityFeatureStateFeatureStateValue": ".edge_identity_feature_state_feature_state_value",
    "EdgeIdentitySourceIdentityRequest": ".edge_identity_source_identity_request",
    "EdgeIdentityTraits": ".edge_identity_traits",
    "EdgeIdentityUpdate": ".edge_identity_update",
    "EdgeIdentityWithIdentifierFeatureStateRequestBody": ".edge_identity_with_identifier_feature_state_request_body",
    "EdgeIdentityWithIdentifierFeatureStateRequestBodyFeature": ".edge_identity_with_identifier_feature_state_request_body_feature",
    "EdgeIdentityWithIdentifierFeatureStateRequestBodyFeatureStateValue": ".edge_identity_with_identifier_feature_state_request_body_feature_state_value",
    "EdgeMultivariateFeatureStateValue": ".edge_multivariate_feature_state_value",
    "EdgeV2MigrationStatusEnum": ".edge_v2migration_status_enum",
    "EnvironmentApiKey": ".environment_api_key",
    "EnvironmentDefault": ".environment_default",
    "EnvironmentFeatureVersion": ".environment_feature_version",
    "EnvironmentFeatureVersionChangeRequest": ".environment_feature_version_change_request",
    "EnvironmentFeatureVersionCreate": ".environment_feature_version_create",
    "EnvironmentFeatureVersionPublish": ".environment_feature_version_publish",
    "EnvironmentFeatureVersionRetrieve": ".environment_feature_version_retrieve",
    "EnvironmentMetrics": ".environment_metrics",
    "EnvironmentRetrieveSerializerWithMetadata": ".environment_retrieve_serializer_with_metadata",
    "EnvironmentSerializerLight": ".environment_serializer_light",
    "EnvironmentSerializerWithMetadata": ".environment_serializer_with_metadata",
    "Error": ".error",
    "ExperimentResults": ".experiment_results",
    "ExperimentStatistics": ".experiment_statistics",
    "ExperimentVariantResult": ".experiment_variant_result",
    "FeatureEvaluationData": ".feature_evaluation_data",
    "FeatureExport": ".feature_export",
    "FeatureExternalResource": ".feature_external_resource",
    "FeatureExternalResourceTypeEnum": ".feature_external_resource_type_enum",
    "FeatureFlagCodeReferencesRepositoryCount": ".feature_flag_code_references_repository_count",
    "FeatureFlagCodeReferencesRepositorySummary": ".feature_flag_code_references_repository_summary",
    "FeatureFlagCodeReferencesScan": ".feature_flag_code_references_scan",
    "FeatureGroupOwnerInput": ".feature_group_owner_input",
    "FeatureHealthEvent": ".feature_health_event",
    "FeatureHealthEventReason": ".feature_health_event_reason",
    "FeatureHealthEventReasonTextBlock": ".feature_health_event_reason_text_block",
    "FeatureHealthEventReasonUrlBlock": ".feature_health_event_reason_url_block",
    "FeatureHealthEventTypeEnum": ".feature_health_event_type_enum",
    "FeatureHealthProvider": ".feature_health_provider",
    "FeatureIdentifier": ".feature_identifier",
    "FeatureImport": ".feature_import",
    "FeatureImportStrategyEnum": ".feature_import_strategy_enum",
    "FeatureImportUpload": ".feature_import_upload",
    "FeatureImportUploadStrategyEnum": ".feature_import_upload_strategy_enum",
    "FeatureInfluxData": ".feature_influx_data",
    "FeatureMvOptionsValuesResponse": ".feature_mv_options_values_response",
    "FeatureMvOptionsValuesResponseControlValue": ".feature_mv_options_values_response_control_value",
    "FeatureOwnerInput": ".feature_owner_input",
    "FeatureSegmentChangePriorities": ".feature_segment_change_priorities",
    "FeatureSegmentCreate": ".feature_segment_create",
    "FeatureSegmentList": ".feature_segment_list",
    "FeatureStateSerializerBasic": ".feature_state_serializer_basic",
    "FeatureStateSerializerBasicFeatureStateValue": ".feature_state_serializer_basic_feature_state_value",
    "FeatureStateSerializerCreate": ".feature_state_serializer_create",
    "FeatureStateSerializerSmall": ".feature_state_serializer_small",
    "FeatureStateSerializerSmallFeatureStateValue": ".feature_state_serializer_small_feature_state_value",
    "FeatureStateSerializerWithIdentity": ".feature_state_serializer_with_identity",
    "FeatureStateSerializerWithIdentityFeatureStateValue": ".feature_state_serializer_with_identity_feature_state_value",
    "FeatureStateValue": ".feature_state_value",
    "FeatureStateValueType": ".feature_state_value_type",
    "FeatureUpdateSegmentData": ".feature_update_segment_data",
    "FeatureValue": ".feature_value",
    "FeatureValueTypeEnum": ".feature_value_type_enum",
    "GetEdgeIdentityOverrides": ".get_edge_identity_overrides",
    "GetEdgeIdentityOverridesResult": ".get_edge_identity_overrides_result",
    "GetHostedPageForSubscriptionUpgrade": ".get_hosted_page_for_subscription_upgrade",
    "GithubConfiguration": ".github_configuration",
    "GithubLogin": ".github_login",
    "GithubLoginSignUpType": ".github_login_sign_up_type",
    "GithubRepository": ".github_repository",
    "GoogleLogin": ".google_login",
    "GoogleLoginSignUpType": ".google_login_sign_up_type",
    "GrafanaOrganisationConfiguration": ".grafana_organisation_configuration",
    "GrafanaProjectConfiguration": ".grafana_project_configuration",
    "Group": ".group",
    "GroupRole": ".group_role",
    "HeapConfiguration": ".heap_configuration",
    "IdentifierOnlyIdentity": ".identifier_only_identity",
    "Identity": ".identity",
    "IdentityAllFeatureStates": ".identity_all_feature_states",
    "IdentityAllFeatureStatesFeature": ".identity_all_feature_states_feature",
    "IdentityAllFeatureStatesFeatureStateValue": ".identity_all_feature_states_feature_state_value",
    "IdentityAllFeatureStatesMvFeatureOption": ".identity_all_feature_states_mv_feature_option",
    "IdentityAllFeatureStatesMvFeatureOptionValue": ".identity_all_feature_states_mv_feature_option_value",
    "IdentityAllFeatureStatesMvFeatureStateValue": ".identity_all_feature_states_mv_feature_state_value",
    "IdentityAllFeatureStatesSegment": ".identity_all_feature_states_segment",
    "IdentitySourceIdentityRequest": ".identity_source_identity_request",
    "IncrementTraitValue": ".increment_trait_value",
    "InfluxData": ".influx_data",
    "Invite": ".invite",
    "InviteLink": ".invite_link",
    "InviteList": ".invite_list",
    "Labels": ".labels",
    "LaunchDarklyImportRequest": ".launch_darkly_import_request",
    "LaunchDarklyImportRequestStatus": ".launch_darkly_import_request_status",
    "LaunchDarklyImportRequestStatusResult": ".launch_darkly_import_request_status_result",
    "ListFeature": ".list_feature",
    "ListUserEnvironmentPermission": ".list_user_environment_permission",
    "ListUserPermissionGroup": ".list_user_permission_group",
    "ListUserPermissionGroupEnvironmentPermission": ".list_user_permission_group_environment_permission",
    "ListUserPermissionGroupMembership": ".list_user_permission_group_membership",
    "ListUserPermissionGroupProjectPermission": ".list_user_permission_group_project_permission",
    "ListUserProjectPermission": ".list_user_project_permission",
    "MasterApiKey": ".master_api_key",
    "MasterApiKeyRole": ".master_api_key_role",
    "MetaDataModelField": ".meta_data_model_field",
    "Metadata": ".metadata",
    "MetadataField": ".metadata_field",
    "MetadataFieldTypeEnum": ".metadata_field_type_enum",
    "MetadataModelFieldNested": ".metadata_model_field_nested",
    "MetadataModelFieldRequirement": ".metadata_model_field_requirement",
    "MetricItem": ".metric_item",
    "MixpanelConfiguration": ".mixpanel_configuration",
    "Monitoring": ".monitoring",
    "MultiInvites": ".multi_invites",
    "MultivariateFeatureOption": ".multivariate_feature_option",
    "MultivariateFeatureOptionType": ".multivariate_feature_option_type",
    "MultivariateFeatureStateValue": ".multivariate_feature_state_value",
    "MultivariateOptionValues": ".multivariate_option_values",
    "MultivariateOptionValuesValue": ".multivariate_option_values_value",
    "NameEnum": ".name_enum",
    "NestedMultivariateFeatureOption": ".nested_multivariate_feature_option",
    "NestedMultivariateFeatureOptionType": ".nested_multivariate_feature_option_type",
    "NestedSegmentRule": ".nested_segment_rule",
    "NewRelicConfiguration": ".new_relic_configuration",
    "NullEnum": ".null_enum",
    "OrganisationApiUsageNotification": ".organisation_api_usage_notification",
    "OrganisationSerializerBasic": ".organisation_serializer_basic",
    "OrganisationSerializerFull": ".organisation_serializer_full",
    "OrganisationWebhook": ".organisation_webhook",
    "PaginatedAuditLogListList": ".paginated_audit_log_list_list",
    "PaginatedContentTypeList": ".paginated_content_type_list",
    "PaginatedEdgeIdentityList": ".paginated_edge_identity_list",
    "PaginatedEdgeIdentityTraitsList": ".paginated_edge_identity_traits_list",
    "PaginatedEnvironmentFeatureVersionList": ".paginated_environment_feature_version_list",
    "PaginatedEnvironmentMetricsList": ".paginated_environment_metrics_list",
    "PaginatedEnvironmentSerializerWithMetadataList": ".paginated_environment_serializer_with_metadata_list",
    "PaginatedFeatureExportList": ".paginated_feature_export_list",
    "PaginatedFeatureExternalResourceList": ".paginated_feature_external_resource_list",
    "PaginatedFeatureImportList": ".paginated_feature_import_list",
    "PaginatedFeatureSegmentListList": ".paginated_feature_segment_list_list",
    "PaginatedFeatureStateSerializerWithIdentityList": ".paginated_feature_state_serializer_with_identity_list",
    "PaginatedGithubConfigurationList": ".paginated_github_configuration_list",
    "PaginatedGithubRepositoryList": ".paginated_github_repository_list",
    "PaginatedGroupRoleList": ".paginated_group_role_list",
    "PaginatedIdentityAllFeatureStatesList": ".paginated_identity_all_feature_states_list",
    "PaginatedIdentityList": ".paginated_identity_list",
    "PaginatedInviteListList": ".paginated_invite_list_list",
    "PaginatedListFeatureList": ".paginated_list_feature_list",
    "PaginatedListUserPermissionGroupList": ".paginated_list_user_permission_group_list",
    "PaginatedMasterApiKeyList": ".paginated_master_api_key_list",
    "PaginatedMasterApiKeyRoleList": ".paginated_master_api_key_role_list",
    "PaginatedMetaDataModelFieldList": ".paginated_meta_data_model_field_list",
    "PaginatedMetadataFieldList": ".paginated_metadata_field_list",
    "PaginatedMultivariateFeatureOptionList": ".paginated_multivariate_feature_option_list",
    "PaginatedOrganisationApiUsageNotificationList": ".paginated_organisation_api_usage_notification_list",
    "PaginatedOrganisationSerializerFullList": ".paginated_organisation_serializer_full_list",
    "PaginatedOrganisationWebhookList": ".paginated_organisation_webhook_list",
    "PaginatedPermissionModelList": ".paginated_permission_model_list",
    "PaginatedProjectChangeRequestListList": ".paginated_project_change_request_list_list",
    "PaginatedReleasePipelineList": ".paginated_release_pipeline_list",
    "PaginatedRoleEnvironmentPermissionList": ".paginated_role_environment_permission_list",
    "PaginatedRoleList": ".paginated_role_list",
    "PaginatedRoleOrganisationPermisssionList": ".paginated_role_organisation_permisssion_list",
    "PaginatedRoleProjectPermissionList": ".paginated_role_project_permission_list",
    "PaginatedSamlAttributeMappingList": ".paginated_saml_attribute_mapping_list",
    "PaginatedSamlConfigurationList": ".paginated_saml_configuration_list",
    "PaginatedSegmentList": ".paginated_segment_list",
    "PaginatedTagList": ".paginated_tag_list",
    "PaginatedTraitList": ".paginated_trait_list",
    "PaginatedUserList": ".paginated_user_list",
    "PaginatedUserRoleList": ".paginated_user_role_list",
    "PaginatedWritableNestedFeatureStateList": ".paginated_writable_nested_feature_state_list",
    "PasswordResetConfirmRetype": ".password_reset_confirm_retype",
    "PatchedAmplitudeConfiguration": ".patched_amplitude_configuration",
    "PatchedChangeRequestUpdate": ".patched_change_request_update",
    "PatchedCreateUpdateEnvironment": ".patched_create_update_environment",
    "PatchedCreateUpdateUserEnvironmentPermission": ".patched_create_update_user_environment_permission",
    "PatchedCreateUpdateUserPermissionGroupEnvironmentPermission": ".patched_create_update_user_permission_group_environment_permission",
    "PatchedCreateUpdateUserPermissionGroupProjectPermission": ".patched_create_update_user_permission_group_project_permission",
    "PatchedCreateUpdateUserProjectPermission": ".patched_create_update_user_project_permission",
    "PatchedCustomEnvironmentFeatureVersionFeatureState": ".patched_custom_environment_feature_version_feature_state",
    "PatchedDataDogConfiguration": ".patched_data_dog_configuration",
    "PatchedDynatraceConfiguration": ".patched_dynatrace_configuration",
    "PatchedEdgeIdentityUpdate": ".patched_edge_identity_update",
    "PatchedEnvironmentApiKey": ".patched_environment_api_key",
    "PatchedFeatureExternalResource": ".patched_feature_external_resource",
    "PatchedFeatureSegmentCreate": ".patched_feature_segment_create",
    "PatchedFeatureStateSerializerCreate": ".patched_feature_state_serializer_create",
    "PatchedGithubConfiguration": ".patched_github_configuration",
    "PatchedGithubRepository": ".patched_github_repository",
    "PatchedGrafanaOrganisationConfiguration": ".patched_grafana_organisation_configuration",
    "PatchedGrafanaProjectConfiguration": ".patched_grafana_project_configuration",
    "PatchedGroupRole": ".patched_group_role",
    "PatchedHeapConfiguration": ".patched_heap_configuration",
    "PatchedIdentity": ".patched_identity",
    "PatchedListUserPermissionGroup": ".patched_list_user_permission_group",
    "PatchedMasterApiKey": ".patched_master_api_key",
    "PatchedMasterApiKeyRole": ".patched_master_api_key_role",
    "PatchedMetaDataModelField": ".patched_meta_data_model_field",
    "PatchedMetadataField": ".patched_metadata_field",
    "PatchedMixpanelConfiguration": ".patched_mixpanel_configuration",
    "PatchedMultivariateFeatureOption": ".patched_multivariate_feature_option",
    "PatchedMultivariateFeatureOptionType": ".patched_multivariate_feature_option_type",
    "PatchedNewRelicConfiguration": ".patched_new_relic_configuration",
    "PatchedOrganisationSerializerFull": ".patched_organisation_serializer_full",
    "PatchedOrganisationWebhook": ".patched_organisation_webhook",
    "PatchedProjectChangeRequest": ".patched_project_change_request",
    "PatchedProjectUpdate": ".patched_project_update",
    "PatchedReleasePipeline": ".patched_release_pipeline",
    "PatchedRole": ".patched_role",
    "PatchedRoleEnvironmentPermission": ".patched_role_environment_permission",
    "PatchedRoleOrganisationPermisssion": ".patched_role_organisation_permisssion",
    "PatchedRoleProjectPermission": ".patched_role_project_permission",
    "PatchedRudderstackConfiguration": ".patched_rudderstack_configuration",
    "PatchedSamlAttributeMapping": ".patched_saml_attribute_mapping",
    "PatchedSamlConfiguration": ".patched_saml_configuration",
    "PatchedSamlCurrentUser": ".patched_saml_current_user",
    "PatchedSamlCurrentUserSignUpType": ".patched_saml_current_user_sign_up_type",
    "PatchedSegment": ".patched_segment",
    "PatchedSegmentConfiguration": ".patched_segment_configuration",
    "PatchedSentryChangeTrackingConfiguration": ".patched_sentry_change_tracking_configuration",
    "PatchedSlackEnvironment": ".patched_slack_environment",
    "PatchedTag": ".patched_tag",
    "PatchedTrait": ".patched_trait",
    "PatchedTraitValueType": ".patched_trait_value_type",
    "PatchedUpdateFeature": ".patched_update_feature",
    "PatchedUser": ".patched_user",
    "PatchedUserOrganisationPermissionUpdateCreate": ".patched_user_organisation_permission_update_create",
    "PatchedUserPermissionGroupOrganisationPermissionUpdateCreate": ".patched_user_permission_group_organisation_permission_update_create",
    "PatchedUserRole": ".patched_user_role",
    "PatchedUserSignUpType": ".patched_user_sign_up_type",
    "PatchedWebhook": ".patched_webhook",
    "PatchedWebhookConfiguration": ".patched_webhook_configuration",
    "PatchedWritableNestedFeatureState": ".patched_writable_nested_feature_state",
    "PaymentMethodEnum": ".payment_method_enum",
    "PaymentSourceEnum": ".payment_source_enum",
    "PermissionModel": ".permission_model",
    "PermissionRole": ".permission_role",
    "PermissionsTagBasedPermission": ".permissions_tag_based_permission",
    "PipelineStage": ".pipeline_stage",
    "PortalUrl": ".portal_url",
    "ProjectChangeRequest": ".project_change_request",
    "ProjectChangeRequestList": ".project_change_request_list",
    "ProjectChangeRequestRetrieve": ".project_change_request_retrieve",
    "ProjectCreate": ".project_create",
    "ProjectFeature": ".project_feature",
    "ProjectFeatureType": ".project_feature_type",
    "ProjectList": ".project_list",
    "ProjectRetrieve": ".project_retrieve",
    "ProjectUpdate": ".project_update",
    "ReleasePipeline": ".release_pipeline",
    "ReleasePipelineDetail": ".release_pipeline_detail",
    "ResultEnum": ".result_enum",
    "Role": ".role",
    "RoleEnum": ".role_enum",
    "RoleEnvironmentPermission": ".role_environment_permission",
    "RoleOrganisationPermisssion": ".role_organisation_permisssion",
    "RoleProjectPermission": ".role_project_permission",
    "RudderstackConfiguration": ".rudderstack_configuration",
    "SamlAttributeMapping": ".saml_attribute_mapping",
    "SamlConfiguration": ".saml_configuration",
    "SamlCurrentUser": ".saml_current_user",
    "SamlCurrentUserSignUpType": ".saml_current_user_sign_up_type",
    "SamlLogin": ".saml_login",
    "SamlRequest": ".saml_request",
    "SamlRequestHeaders": ".saml_request_headers",
    "SamlUserToken": ".saml_user_token",
    "Scope": ".scope",
    "SdkAnalyticsFlags": ".sdk_analytics_flags",
    "SdkAnalyticsFlagsSerializerDetail": ".sdk_analytics_flags_serializer_detail",
    "SdkBulkCreateUpdateTrait": ".sdk_bulk_create_update_trait",
    "SdkBulkCreateUpdateTraitTraitValue": ".sdk_bulk_create_update_trait_trait_value",
    "SdkCreateUpdateTrait": ".sdk_create_update_trait",
    "SdkCreateUpdateTraitTraitValue": ".sdk_create_update_trait_trait_value",
    "Segment": ".segment",
    "SegmentAssociatedFeatureState": ".segment_associated_feature_state",
    "SegmentConfiguration": ".segment_configuration",
    "SegmentIdentifier": ".segment_identifier",
    "SegmentOverride": ".segment_override",
    "SegmentRule": ".segment_rule",
    "SegmentRuleTypeEnum": ".segment_rule_type_enum",
    "SelfHostedOnboardingSupportSendRequest": ".self_hosted_onboarding_support_send_request",
    "SendEmailReset": ".send_email_reset",
    "SentryChangeTrackingConfiguration": ".sentry_change_tracking_configuration",
    "SetPasswordRetype": ".set_password_retype",
    "SetUsername": ".set_username",
    "SignUpTypeEnum": ".sign_up_type_enum",
    "SlackChannel": ".slack_channel",
    "SlackChannelList": ".slack_channel_list",
    "SlackEnvironment": ".slack_environment",
    "StageAction": ".stage_action",
    "StageTrigger": ".stage_trigger",
    "StatusEnum": ".status_enum",
    "Subscription": ".subscription",
    "SubscriptionBillingStatus": ".subscription_billing_status",
    "SubscriptionDetails": ".subscription_details",
    "SubscriptionDetailsPaymentSource": ".subscription_details_payment_source",
    "SubscriptionPaymentMethod": ".subscription_payment_method",
    "Tag": ".tag",
    "TagBasedPermission": ".tag_based_permission",
    "TagTypeEnum": ".tag_type_enum",
    "Telemetry": ".telemetry",
    "TestWebhook": ".test_webhook",
    "TestWebhookErrorResponse": ".test_webhook_error_response",
    "TestWebhookSuccessResponse": ".test_webhook_success_response",
    "TokenCreate": ".token_create",
    "Trait": ".trait",
    "TraitKeys": ".trait_keys",
    "TraitValueType": ".trait_value_type",
    "TriggerTypeEnum": ".trigger_type_enum",
    "Type975Enum": ".type975enum",
    "TypeD77Enum": ".type_d77enum",
    "UpdateChangeRequestFeatureState": ".update_change_request_feature_state",
    "UpdateFeature": ".update_feature",
    "UpdateFlag": ".update_flag",
    "UpdateFlagV2": ".update_flag_v2",
    "UpdateSubscription": ".update_subscription",
    "UsageData": ".usage_data",
    "UsageTotalCount": ".usage_total_count",
    "User": ".user",
    "UserDetailedPermissions": ".user_detailed_permissions",
    "UserId": ".user_id",
    "UserIds": ".user_ids",
    "UserList": ".user_list",
    "UserObjectPermissions": ".user_object_permissions",
    "UserOrganisation": ".user_organisation",
    "UserOrganisationPermissionList": ".user_organisation_permission_list",
    "UserOrganisationPermissionUpdateCreate": ".user_organisation_permission_update_create",
    "UserPermissionGroup": ".user_permission_group",
    "UserPermissionGroupMembership": ".user_permission_group_membership",
    "UserPermissionGroupOrganisationPermissionList": ".user_permission_group_organisation_permission_list",
    "UserPermissionGroupOrganisationPermissionUpdateCreate": ".user_permission_group_organisation_permission_update_create",
    "UserPermissionGroupSerializerDetail": ".user_permission_group_serializer_detail",
    "UserPermissionGroupSummary": ".user_permission_group_summary",
    "UserRole": ".user_role",
    "UserSignUpType": ".user_sign_up_type",
    "UsernameResetConfirm": ".username_reset_confirm",
    "UtmData": ".utm_data",
    "V1EnvironmentDocumentResponse": ".v1environment_document_response",
    "V1EnvironmentDocumentResponseFeature": ".v1environment_document_response_feature",
    "V1EnvironmentDocumentResponseFeatureSegment": ".v1environment_document_response_feature_segment",
    "V1EnvironmentDocumentResponseFeatureState": ".v1environment_document_response_feature_state",
    "V1EnvironmentDocumentResponseFeatureStateFeatureStateValue": ".v1environment_document_response_feature_state_feature_state_value",
    "V1EnvironmentDocumentResponseIdentityOverride": ".v1environment_document_response_identity_override",
    "V1EnvironmentDocumentResponseMultivariateFeatureOption": ".v1environment_document_response_multivariate_feature_option",
    "V1EnvironmentDocumentResponseMultivariateFeatureStateValue": ".v1environment_document_response_multivariate_feature_state_value",
    "V1EnvironmentDocumentResponseProject": ".v1environment_document_response_project",
    "V1EnvironmentDocumentResponseSegment": ".v1environment_document_response_segment",
    "V1EnvironmentDocumentResponseSegmentCondition": ".v1environment_document_response_segment_condition",
    "V1EnvironmentDocumentResponseSegmentConditionOperatorEnum": ".v1environment_document_response_segment_condition_operator_enum",
    "V1EnvironmentDocumentResponseSegmentRule": ".v1environment_document_response_segment_rule",
    "V1EnvironmentDocumentResponseSegmentRuleTypeEnum": ".v1environment_document_response_segment_rule_type_enum",
    "V1IdentitiesRequest": ".v1identities_request",
    "V1IdentitiesRequestTraitInput": ".v1identities_request_trait_input",
    "V1IdentitiesRequestTraitInputTraitValue": ".v1identities_request_trait_input_trait_value",
    "V1IdentitiesResponse": ".v1identities_response",
    "V1IdentitiesResponseFeature": ".v1identities_response_feature",
    "V1IdentitiesResponseTrait": ".v1identities_response_trait",
    "V1IdentitiesResponseTraitTraitValue": ".v1identities_response_trait_trait_value",
    "V1IdentitiesResponseV1Flag": ".v1identities_response_v1flag",
    "V1IdentitiesResponseV1FlagFeatureStateValue": ".v1identities_response_v1flag_feature_state_value",
    "ValueTypeEnum": ".value_type_enum",
    "VcsProviderEnum": ".vcs_provider_enum",
    "VersionChangeSet": ".version_change_set",
    "Webhook": ".webhook",
    "WebhookConfiguration": ".webhook_configuration",
    "WebhookScopeTypeEnum": ".webhook_scope_type_enum",
    "WorkflowsError": ".workflows_error",
    "WritableNestedFeatureState": ".writable_nested_feature_state",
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
    "ActionTypeEnum",
    "Activation",
    "AmplitudeConfiguration",
    "AuditLogList",
    "AuditLogRetrieve",
    "AuditLogRetrieveChangeDetailsItem",
    "AuditLogRetrieveChangeDetailsItemNew",
    "AuditLogRetrieveChangeDetailsItemOld",
    "BaseEdgeIdentityFeatureState",
    "BaseEdgeIdentityFeatureStateFeatureStateValue",
    "BaseUrlEnum",
    "BillingStatusEnum",
    "BlankEnum",
    "ChangeRequestApproval",
    "ChangeRequestCreate",
    "ChangeRequestGroupAssignment",
    "ChangeRequestList",
    "ChangeRequestRetrieve",
    "ChangeRequestSegment",
    "ChangeRequestUpdate",
    "ChangeTypeEnum",
    "CloneEnvironment",
    "CloneSegment",
    "CodeReferenceDetail",
    "CodeReferenceSubmit",
    "Condition",
    "ConditionOperatorEnum",
    "Conflict",
    "ContentType",
    "CreateChangeRequestFeatureState",
    "CreateFeature",
    "CreateFeatureExport",
    "CreateFeatureHealthProvider",
    "CreateLaunchDarklyImportRequest",
    "CreateUpdateEnvironment",
    "CreateUpdateUserEnvironmentPermission",
    "CreateUpdateUserPermissionGroupEnvironmentPermission",
    "CreateUpdateUserPermissionGroupProjectPermission",
    "CreateUpdateUserProjectPermission",
    "CustomCreateSegmentOverrideFeatureSegment",
    "CustomCreateSegmentOverrideFeatureState",
    "CustomEnvironmentFeatureVersionFeatureState",
    "CustomToken",
    "CustomUserCreate",
    "CustomUserCreateSignUpType",
    "DataDogConfiguration",
    "DeleteAllTraitKeys",
    "DeleteSegmentOverride",
    "DerivedFrom",
    "DetailedPermissions",
    "DjangoAttributeNameEnum",
    "DynatraceConfiguration",
    "EdgeIdentity",
    "EdgeIdentityFeatureState",
    "EdgeIdentityFeatureStateFeatureStateValue",
    "EdgeIdentitySourceIdentityRequest",
    "EdgeIdentityTraits",
    "EdgeIdentityUpdate",
    "EdgeIdentityWithIdentifierFeatureStateRequestBody",
    "EdgeIdentityWithIdentifierFeatureStateRequestBodyFeature",
    "EdgeIdentityWithIdentifierFeatureStateRequestBodyFeatureStateValue",
    "EdgeMultivariateFeatureStateValue",
    "EdgeV2MigrationStatusEnum",
    "EnvironmentApiKey",
    "EnvironmentDefault",
    "EnvironmentFeatureVersion",
    "EnvironmentFeatureVersionChangeRequest",
    "EnvironmentFeatureVersionCreate",
    "EnvironmentFeatureVersionPublish",
    "EnvironmentFeatureVersionRetrieve",
    "EnvironmentMetrics",
    "EnvironmentRetrieveSerializerWithMetadata",
    "EnvironmentSerializerLight",
    "EnvironmentSerializerWithMetadata",
    "Error",
    "ExperimentResults",
    "ExperimentStatistics",
    "ExperimentVariantResult",
    "FeatureEvaluationData",
    "FeatureExport",
    "FeatureExternalResource",
    "FeatureExternalResourceTypeEnum",
    "FeatureFlagCodeReferencesRepositoryCount",
    "FeatureFlagCodeReferencesRepositorySummary",
    "FeatureFlagCodeReferencesScan",
    "FeatureGroupOwnerInput",
    "FeatureHealthEvent",
    "FeatureHealthEventReason",
    "FeatureHealthEventReasonTextBlock",
    "FeatureHealthEventReasonUrlBlock",
    "FeatureHealthEventTypeEnum",
    "FeatureHealthProvider",
    "FeatureIdentifier",
    "FeatureImport",
    "FeatureImportStrategyEnum",
    "FeatureImportUpload",
    "FeatureImportUploadStrategyEnum",
    "FeatureInfluxData",
    "FeatureMvOptionsValuesResponse",
    "FeatureMvOptionsValuesResponseControlValue",
    "FeatureOwnerInput",
    "FeatureSegmentChangePriorities",
    "FeatureSegmentCreate",
    "FeatureSegmentList",
    "FeatureStateSerializerBasic",
    "FeatureStateSerializerBasicFeatureStateValue",
    "FeatureStateSerializerCreate",
    "FeatureStateSerializerSmall",
    "FeatureStateSerializerSmallFeatureStateValue",
    "FeatureStateSerializerWithIdentity",
    "FeatureStateSerializerWithIdentityFeatureStateValue",
    "FeatureStateValue",
    "FeatureStateValueType",
    "FeatureUpdateSegmentData",
    "FeatureValue",
    "FeatureValueTypeEnum",
    "GetEdgeIdentityOverrides",
    "GetEdgeIdentityOverridesResult",
    "GetHostedPageForSubscriptionUpgrade",
    "GithubConfiguration",
    "GithubLogin",
    "GithubLoginSignUpType",
    "GithubRepository",
    "GoogleLogin",
    "GoogleLoginSignUpType",
    "GrafanaOrganisationConfiguration",
    "GrafanaProjectConfiguration",
    "Group",
    "GroupRole",
    "HeapConfiguration",
    "IdentifierOnlyIdentity",
    "Identity",
    "IdentityAllFeatureStates",
    "IdentityAllFeatureStatesFeature",
    "IdentityAllFeatureStatesFeatureStateValue",
    "IdentityAllFeatureStatesMvFeatureOption",
    "IdentityAllFeatureStatesMvFeatureOptionValue",
    "IdentityAllFeatureStatesMvFeatureStateValue",
    "IdentityAllFeatureStatesSegment",
    "IdentitySourceIdentityRequest",
    "IncrementTraitValue",
    "InfluxData",
    "Invite",
    "InviteLink",
    "InviteList",
    "Labels",
    "LaunchDarklyImportRequest",
    "LaunchDarklyImportRequestStatus",
    "LaunchDarklyImportRequestStatusResult",
    "ListFeature",
    "ListUserEnvironmentPermission",
    "ListUserPermissionGroup",
    "ListUserPermissionGroupEnvironmentPermission",
    "ListUserPermissionGroupMembership",
    "ListUserPermissionGroupProjectPermission",
    "ListUserProjectPermission",
    "MasterApiKey",
    "MasterApiKeyRole",
    "MetaDataModelField",
    "Metadata",
    "MetadataField",
    "MetadataFieldTypeEnum",
    "MetadataModelFieldNested",
    "MetadataModelFieldRequirement",
    "MetricItem",
    "MixpanelConfiguration",
    "Monitoring",
    "MultiInvites",
    "MultivariateFeatureOption",
    "MultivariateFeatureOptionType",
    "MultivariateFeatureStateValue",
    "MultivariateOptionValues",
    "MultivariateOptionValuesValue",
    "NameEnum",
    "NestedMultivariateFeatureOption",
    "NestedMultivariateFeatureOptionType",
    "NestedSegmentRule",
    "NewRelicConfiguration",
    "NullEnum",
    "OrganisationApiUsageNotification",
    "OrganisationSerializerBasic",
    "OrganisationSerializerFull",
    "OrganisationWebhook",
    "PaginatedAuditLogListList",
    "PaginatedContentTypeList",
    "PaginatedEdgeIdentityList",
    "PaginatedEdgeIdentityTraitsList",
    "PaginatedEnvironmentFeatureVersionList",
    "PaginatedEnvironmentMetricsList",
    "PaginatedEnvironmentSerializerWithMetadataList",
    "PaginatedFeatureExportList",
    "PaginatedFeatureExternalResourceList",
    "PaginatedFeatureImportList",
    "PaginatedFeatureSegmentListList",
    "PaginatedFeatureStateSerializerWithIdentityList",
    "PaginatedGithubConfigurationList",
    "PaginatedGithubRepositoryList",
    "PaginatedGroupRoleList",
    "PaginatedIdentityAllFeatureStatesList",
    "PaginatedIdentityList",
    "PaginatedInviteListList",
    "PaginatedListFeatureList",
    "PaginatedListUserPermissionGroupList",
    "PaginatedMasterApiKeyList",
    "PaginatedMasterApiKeyRoleList",
    "PaginatedMetaDataModelFieldList",
    "PaginatedMetadataFieldList",
    "PaginatedMultivariateFeatureOptionList",
    "PaginatedOrganisationApiUsageNotificationList",
    "PaginatedOrganisationSerializerFullList",
    "PaginatedOrganisationWebhookList",
    "PaginatedPermissionModelList",
    "PaginatedProjectChangeRequestListList",
    "PaginatedReleasePipelineList",
    "PaginatedRoleEnvironmentPermissionList",
    "PaginatedRoleList",
    "PaginatedRoleOrganisationPermisssionList",
    "PaginatedRoleProjectPermissionList",
    "PaginatedSamlAttributeMappingList",
    "PaginatedSamlConfigurationList",
    "PaginatedSegmentList",
    "PaginatedTagList",
    "PaginatedTraitList",
    "PaginatedUserList",
    "PaginatedUserRoleList",
    "PaginatedWritableNestedFeatureStateList",
    "PasswordResetConfirmRetype",
    "PatchedAmplitudeConfiguration",
    "PatchedChangeRequestUpdate",
    "PatchedCreateUpdateEnvironment",
    "PatchedCreateUpdateUserEnvironmentPermission",
    "PatchedCreateUpdateUserPermissionGroupEnvironmentPermission",
    "PatchedCreateUpdateUserPermissionGroupProjectPermission",
    "PatchedCreateUpdateUserProjectPermission",
    "PatchedCustomEnvironmentFeatureVersionFeatureState",
    "PatchedDataDogConfiguration",
    "PatchedDynatraceConfiguration",
    "PatchedEdgeIdentityUpdate",
    "PatchedEnvironmentApiKey",
    "PatchedFeatureExternalResource",
    "PatchedFeatureSegmentCreate",
    "PatchedFeatureStateSerializerCreate",
    "PatchedGithubConfiguration",
    "PatchedGithubRepository",
    "PatchedGrafanaOrganisationConfiguration",
    "PatchedGrafanaProjectConfiguration",
    "PatchedGroupRole",
    "PatchedHeapConfiguration",
    "PatchedIdentity",
    "PatchedListUserPermissionGroup",
    "PatchedMasterApiKey",
    "PatchedMasterApiKeyRole",
    "PatchedMetaDataModelField",
    "PatchedMetadataField",
    "PatchedMixpanelConfiguration",
    "PatchedMultivariateFeatureOption",
    "PatchedMultivariateFeatureOptionType",
    "PatchedNewRelicConfiguration",
    "PatchedOrganisationSerializerFull",
    "PatchedOrganisationWebhook",
    "PatchedProjectChangeRequest",
    "PatchedProjectUpdate",
    "PatchedReleasePipeline",
    "PatchedRole",
    "PatchedRoleEnvironmentPermission",
    "PatchedRoleOrganisationPermisssion",
    "PatchedRoleProjectPermission",
    "PatchedRudderstackConfiguration",
    "PatchedSamlAttributeMapping",
    "PatchedSamlConfiguration",
    "PatchedSamlCurrentUser",
    "PatchedSamlCurrentUserSignUpType",
    "PatchedSegment",
    "PatchedSegmentConfiguration",
    "PatchedSentryChangeTrackingConfiguration",
    "PatchedSlackEnvironment",
    "PatchedTag",
    "PatchedTrait",
    "PatchedTraitValueType",
    "PatchedUpdateFeature",
    "PatchedUser",
    "PatchedUserOrganisationPermissionUpdateCreate",
    "PatchedUserPermissionGroupOrganisationPermissionUpdateCreate",
    "PatchedUserRole",
    "PatchedUserSignUpType",
    "PatchedWebhook",
    "PatchedWebhookConfiguration",
    "PatchedWritableNestedFeatureState",
    "PaymentMethodEnum",
    "PaymentSourceEnum",
    "PermissionModel",
    "PermissionRole",
    "PermissionsTagBasedPermission",
    "PipelineStage",
    "PortalUrl",
    "ProjectChangeRequest",
    "ProjectChangeRequestList",
    "ProjectChangeRequestRetrieve",
    "ProjectCreate",
    "ProjectFeature",
    "ProjectFeatureType",
    "ProjectList",
    "ProjectRetrieve",
    "ProjectUpdate",
    "ReleasePipeline",
    "ReleasePipelineDetail",
    "ResultEnum",
    "Role",
    "RoleEnum",
    "RoleEnvironmentPermission",
    "RoleOrganisationPermisssion",
    "RoleProjectPermission",
    "RudderstackConfiguration",
    "SamlAttributeMapping",
    "SamlConfiguration",
    "SamlCurrentUser",
    "SamlCurrentUserSignUpType",
    "SamlLogin",
    "SamlRequest",
    "SamlRequestHeaders",
    "SamlUserToken",
    "Scope",
    "SdkAnalyticsFlags",
    "SdkAnalyticsFlagsSerializerDetail",
    "SdkBulkCreateUpdateTrait",
    "SdkBulkCreateUpdateTraitTraitValue",
    "SdkCreateUpdateTrait",
    "SdkCreateUpdateTraitTraitValue",
    "Segment",
    "SegmentAssociatedFeatureState",
    "SegmentConfiguration",
    "SegmentIdentifier",
    "SegmentOverride",
    "SegmentRule",
    "SegmentRuleTypeEnum",
    "SelfHostedOnboardingSupportSendRequest",
    "SendEmailReset",
    "SentryChangeTrackingConfiguration",
    "SetPasswordRetype",
    "SetUsername",
    "SignUpTypeEnum",
    "SlackChannel",
    "SlackChannelList",
    "SlackEnvironment",
    "StageAction",
    "StageTrigger",
    "StatusEnum",
    "Subscription",
    "SubscriptionBillingStatus",
    "SubscriptionDetails",
    "SubscriptionDetailsPaymentSource",
    "SubscriptionPaymentMethod",
    "Tag",
    "TagBasedPermission",
    "TagTypeEnum",
    "Telemetry",
    "TestWebhook",
    "TestWebhookErrorResponse",
    "TestWebhookSuccessResponse",
    "TokenCreate",
    "Trait",
    "TraitKeys",
    "TraitValueType",
    "TriggerTypeEnum",
    "Type975Enum",
    "TypeD77Enum",
    "UpdateChangeRequestFeatureState",
    "UpdateFeature",
    "UpdateFlag",
    "UpdateFlagV2",
    "UpdateSubscription",
    "UsageData",
    "UsageTotalCount",
    "User",
    "UserDetailedPermissions",
    "UserId",
    "UserIds",
    "UserList",
    "UserObjectPermissions",
    "UserOrganisation",
    "UserOrganisationPermissionList",
    "UserOrganisationPermissionUpdateCreate",
    "UserPermissionGroup",
    "UserPermissionGroupMembership",
    "UserPermissionGroupOrganisationPermissionList",
    "UserPermissionGroupOrganisationPermissionUpdateCreate",
    "UserPermissionGroupSerializerDetail",
    "UserPermissionGroupSummary",
    "UserRole",
    "UserSignUpType",
    "UsernameResetConfirm",
    "UtmData",
    "V1EnvironmentDocumentResponse",
    "V1EnvironmentDocumentResponseFeature",
    "V1EnvironmentDocumentResponseFeatureSegment",
    "V1EnvironmentDocumentResponseFeatureState",
    "V1EnvironmentDocumentResponseFeatureStateFeatureStateValue",
    "V1EnvironmentDocumentResponseIdentityOverride",
    "V1EnvironmentDocumentResponseMultivariateFeatureOption",
    "V1EnvironmentDocumentResponseMultivariateFeatureStateValue",
    "V1EnvironmentDocumentResponseProject",
    "V1EnvironmentDocumentResponseSegment",
    "V1EnvironmentDocumentResponseSegmentCondition",
    "V1EnvironmentDocumentResponseSegmentConditionOperatorEnum",
    "V1EnvironmentDocumentResponseSegmentRule",
    "V1EnvironmentDocumentResponseSegmentRuleTypeEnum",
    "V1IdentitiesRequest",
    "V1IdentitiesRequestTraitInput",
    "V1IdentitiesRequestTraitInputTraitValue",
    "V1IdentitiesResponse",
    "V1IdentitiesResponseFeature",
    "V1IdentitiesResponseTrait",
    "V1IdentitiesResponseTraitTraitValue",
    "V1IdentitiesResponseV1Flag",
    "V1IdentitiesResponseV1FlagFeatureStateValue",
    "ValueTypeEnum",
    "VcsProviderEnum",
    "VersionChangeSet",
    "Webhook",
    "WebhookConfiguration",
    "WebhookScopeTypeEnum",
    "WorkflowsError",
    "WritableNestedFeatureState",
]
