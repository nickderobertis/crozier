



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .action import Action
    from .action_result import ActionResult
    from .advanced_change_generator_model import AdvancedChangeGeneratorModel
    from .api_error_model import ApiErrorModel
    from .app_details_array import AppDetailsArray
    from .app_details_model import AppDetailsModel
    from .apply_change_modification_model import ApplyChangeModificationModel
    from .approve_request_modification_model import ApproveRequestModificationModel
    from .approve_request_modification_model_policy_request_changes_item import (
        ApproveRequestModificationModelPolicyRequestChangesItem,
    )
    from .arn_array import ArnArray
    from .assume_role_policy_change_model import AssumeRolePolicyChangeModel
    from .authentication_response import AuthenticationResponse
    from .aws_principal_model import AwsPrincipalModel
    from .aws_resource_principal_model import AwsResourcePrincipalModel
    from .cancel_change_modification_model import CancelChangeModificationModel
    from .change_generator_model import ChangeGeneratorModel
    from .change_generator_model_array import ChangeGeneratorModelArray
    from .change_generator_model_array_changes_item import ChangeGeneratorModelArrayChangesItem
    from .change_generator_model_generator_type import ChangeGeneratorModelGeneratorType
    from .change_generator_model_principal import ChangeGeneratorModelPrincipal
    from .change_generator_model_resource_arn import ChangeGeneratorModelResourceArn
    from .change_model import ChangeModel
    from .change_model_array import ChangeModelArray
    from .change_model_array_changes_item import ChangeModelArrayChangesItem
    from .change_model_principal import ChangeModelPrincipal
    from .change_model_status import ChangeModelStatus
    from .change_request_status_modification_model import ChangeRequestStatusModificationModel
    from .cloud_account_model import CloudAccountModel
    from .cloud_account_model_array import CloudAccountModelArray
    from .cloud_account_model_environment import CloudAccountModelEnvironment
    from .cloud_account_model_status import CloudAccountModelStatus
    from .cloud_account_model_type import CloudAccountModelType
    from .cloud_trail_details_model import CloudTrailDetailsModel
    from .cloud_trail_error import CloudTrailError
    from .cloud_trail_error_array import CloudTrailErrorArray
    from .comment_model import CommentModel
    from .comment_request_modification_model import CommentRequestModificationModel
    from .create_clone_request_response import CreateCloneRequestResponse
    from .crud_change_generator_model import CrudChangeGeneratorModel
    from .custom_iam_change_generator_model import CustomIamChangeGeneratorModel
    from .data_table_response import DataTableResponse
    from .eligible_roles_model import EligibleRolesModel
    from .eligible_roles_model_array import EligibleRolesModelArray
    from .extended_aws_principal_model import ExtendedAwsPrincipalModel
    from .extended_request_model import ExtendedRequestModel
    from .generic_change_generator_model import GenericChangeGeneratorModel
    from .generic_change_generator_model_resource_arn import GenericChangeGeneratorModelResourceArn
    from .generic_file_change_model import GenericFileChangeModel
    from .generic_file_change_model_encoding import GenericFileChangeModelEncoding
    from .honeybee_aws_resource_template_principal_model import HoneybeeAwsResourceTemplatePrincipalModel
    from .inline_policy_change_model import InlinePolicyChangeModel
    from .login_attempt_model import LoginAttemptModel
    from .managed_policy_change_model import ManagedPolicyChangeModel
    from .managed_policy_resource_change_model import ManagedPolicyResourceChangeModel
    from .move_to_pending_request_modification_model import MoveToPendingRequestModificationModel
    from .permissions_boundary_change_model import PermissionsBoundaryChangeModel
    from .policy_check_model import PolicyCheckModel
    from .policy_check_model_item import PolicyCheckModelItem
    from .policy_model import PolicyModel
    from .policy_request_modification_request_model import PolicyRequestModificationRequestModel
    from .policy_request_modification_request_model_modification_model import (
        PolicyRequestModificationRequestModelModificationModel,
        PolicyRequestModificationRequestModelModificationModel_AddComment,
        PolicyRequestModificationRequestModelModificationModel_UpdateChange,
    )
    from .policy_request_modification_response_model import PolicyRequestModificationResponseModel
    from .policy_request_modification_response_model_action_results_item import (
        PolicyRequestModificationResponseModelActionResultsItem,
    )
    from .policy_statement import PolicyStatement
    from .post_generate_changes_response import PostGenerateChangesResponse
    from .principal_model import PrincipalModel
    from .principal_model_principal_type import PrincipalModelPrincipalType
    from .registration_attempt_model import RegistrationAttemptModel
    from .request_creation_response import RequestCreationResponse
    from .request_model import RequestModel
    from .request_model_principal import RequestModelPrincipal
    from .request_model_request_status import RequestModelRequestStatus
    from .request_modification_base_model import RequestModificationBaseModel
    from .request_modification_base_model_command import RequestModificationBaseModelCommand
    from .resource_model import ResourceModel
    from .resource_policy_change_model import ResourcePolicyChangeModel
    from .resource_tag_change_model import ResourceTagChangeModel
    from .resource_tag_change_model_tag_action import ResourceTagChangeModelTagAction
    from .s3change_generator_model import S3ChangeGeneratorModel
    from .s3change_generator_model_resource_arn import S3ChangeGeneratorModelResourceArn
    from .s3details_model import S3DetailsModel
    from .s3error import S3Error
    from .s3error_array import S3ErrorArray
    from .service_control_policy_array_model import ServiceControlPolicyArrayModel
    from .service_control_policy_details_model import ServiceControlPolicyDetailsModel
    from .service_control_policy_model import ServiceControlPolicyModel
    from .service_control_policy_target_model import ServiceControlPolicyTargetModel
    from .ses_change_generator_model import SesChangeGeneratorModel
    from .sns_change_generator_model import SnsChangeGeneratorModel
    from .sqs_change_generator_model import SqsChangeGeneratorModel
    from .update_change_modification_model import UpdateChangeModificationModel
    from .user_management_model import UserManagementModel
    from .user_management_model_user_management_action import UserManagementModelUserManagementAction
    from .user_model import UserModel
    from .web_response import WebResponse
    from .web_response_data import WebResponseData
    from .web_response_status import WebResponseStatus
_dynamic_imports: typing.Dict[str, str] = {
    "Action": ".action",
    "ActionResult": ".action_result",
    "AdvancedChangeGeneratorModel": ".advanced_change_generator_model",
    "ApiErrorModel": ".api_error_model",
    "AppDetailsArray": ".app_details_array",
    "AppDetailsModel": ".app_details_model",
    "ApplyChangeModificationModel": ".apply_change_modification_model",
    "ApproveRequestModificationModel": ".approve_request_modification_model",
    "ApproveRequestModificationModelPolicyRequestChangesItem": ".approve_request_modification_model_policy_request_changes_item",
    "ArnArray": ".arn_array",
    "AssumeRolePolicyChangeModel": ".assume_role_policy_change_model",
    "AuthenticationResponse": ".authentication_response",
    "AwsPrincipalModel": ".aws_principal_model",
    "AwsResourcePrincipalModel": ".aws_resource_principal_model",
    "CancelChangeModificationModel": ".cancel_change_modification_model",
    "ChangeGeneratorModel": ".change_generator_model",
    "ChangeGeneratorModelArray": ".change_generator_model_array",
    "ChangeGeneratorModelArrayChangesItem": ".change_generator_model_array_changes_item",
    "ChangeGeneratorModelGeneratorType": ".change_generator_model_generator_type",
    "ChangeGeneratorModelPrincipal": ".change_generator_model_principal",
    "ChangeGeneratorModelResourceArn": ".change_generator_model_resource_arn",
    "ChangeModel": ".change_model",
    "ChangeModelArray": ".change_model_array",
    "ChangeModelArrayChangesItem": ".change_model_array_changes_item",
    "ChangeModelPrincipal": ".change_model_principal",
    "ChangeModelStatus": ".change_model_status",
    "ChangeRequestStatusModificationModel": ".change_request_status_modification_model",
    "CloudAccountModel": ".cloud_account_model",
    "CloudAccountModelArray": ".cloud_account_model_array",
    "CloudAccountModelEnvironment": ".cloud_account_model_environment",
    "CloudAccountModelStatus": ".cloud_account_model_status",
    "CloudAccountModelType": ".cloud_account_model_type",
    "CloudTrailDetailsModel": ".cloud_trail_details_model",
    "CloudTrailError": ".cloud_trail_error",
    "CloudTrailErrorArray": ".cloud_trail_error_array",
    "CommentModel": ".comment_model",
    "CommentRequestModificationModel": ".comment_request_modification_model",
    "CreateCloneRequestResponse": ".create_clone_request_response",
    "CrudChangeGeneratorModel": ".crud_change_generator_model",
    "CustomIamChangeGeneratorModel": ".custom_iam_change_generator_model",
    "DataTableResponse": ".data_table_response",
    "EligibleRolesModel": ".eligible_roles_model",
    "EligibleRolesModelArray": ".eligible_roles_model_array",
    "ExtendedAwsPrincipalModel": ".extended_aws_principal_model",
    "ExtendedRequestModel": ".extended_request_model",
    "GenericChangeGeneratorModel": ".generic_change_generator_model",
    "GenericChangeGeneratorModelResourceArn": ".generic_change_generator_model_resource_arn",
    "GenericFileChangeModel": ".generic_file_change_model",
    "GenericFileChangeModelEncoding": ".generic_file_change_model_encoding",
    "HoneybeeAwsResourceTemplatePrincipalModel": ".honeybee_aws_resource_template_principal_model",
    "InlinePolicyChangeModel": ".inline_policy_change_model",
    "LoginAttemptModel": ".login_attempt_model",
    "ManagedPolicyChangeModel": ".managed_policy_change_model",
    "ManagedPolicyResourceChangeModel": ".managed_policy_resource_change_model",
    "MoveToPendingRequestModificationModel": ".move_to_pending_request_modification_model",
    "PermissionsBoundaryChangeModel": ".permissions_boundary_change_model",
    "PolicyCheckModel": ".policy_check_model",
    "PolicyCheckModelItem": ".policy_check_model_item",
    "PolicyModel": ".policy_model",
    "PolicyRequestModificationRequestModel": ".policy_request_modification_request_model",
    "PolicyRequestModificationRequestModelModificationModel": ".policy_request_modification_request_model_modification_model",
    "PolicyRequestModificationRequestModelModificationModel_AddComment": ".policy_request_modification_request_model_modification_model",
    "PolicyRequestModificationRequestModelModificationModel_UpdateChange": ".policy_request_modification_request_model_modification_model",
    "PolicyRequestModificationResponseModel": ".policy_request_modification_response_model",
    "PolicyRequestModificationResponseModelActionResultsItem": ".policy_request_modification_response_model_action_results_item",
    "PolicyStatement": ".policy_statement",
    "PostGenerateChangesResponse": ".post_generate_changes_response",
    "PrincipalModel": ".principal_model",
    "PrincipalModelPrincipalType": ".principal_model_principal_type",
    "RegistrationAttemptModel": ".registration_attempt_model",
    "RequestCreationResponse": ".request_creation_response",
    "RequestModel": ".request_model",
    "RequestModelPrincipal": ".request_model_principal",
    "RequestModelRequestStatus": ".request_model_request_status",
    "RequestModificationBaseModel": ".request_modification_base_model",
    "RequestModificationBaseModelCommand": ".request_modification_base_model_command",
    "ResourceModel": ".resource_model",
    "ResourcePolicyChangeModel": ".resource_policy_change_model",
    "ResourceTagChangeModel": ".resource_tag_change_model",
    "ResourceTagChangeModelTagAction": ".resource_tag_change_model_tag_action",
    "S3ChangeGeneratorModel": ".s3change_generator_model",
    "S3ChangeGeneratorModelResourceArn": ".s3change_generator_model_resource_arn",
    "S3DetailsModel": ".s3details_model",
    "S3Error": ".s3error",
    "S3ErrorArray": ".s3error_array",
    "ServiceControlPolicyArrayModel": ".service_control_policy_array_model",
    "ServiceControlPolicyDetailsModel": ".service_control_policy_details_model",
    "ServiceControlPolicyModel": ".service_control_policy_model",
    "ServiceControlPolicyTargetModel": ".service_control_policy_target_model",
    "SesChangeGeneratorModel": ".ses_change_generator_model",
    "SnsChangeGeneratorModel": ".sns_change_generator_model",
    "SqsChangeGeneratorModel": ".sqs_change_generator_model",
    "UpdateChangeModificationModel": ".update_change_modification_model",
    "UserManagementModel": ".user_management_model",
    "UserManagementModelUserManagementAction": ".user_management_model_user_management_action",
    "UserModel": ".user_model",
    "WebResponse": ".web_response",
    "WebResponseData": ".web_response_data",
    "WebResponseStatus": ".web_response_status",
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
    "Action",
    "ActionResult",
    "AdvancedChangeGeneratorModel",
    "ApiErrorModel",
    "AppDetailsArray",
    "AppDetailsModel",
    "ApplyChangeModificationModel",
    "ApproveRequestModificationModel",
    "ApproveRequestModificationModelPolicyRequestChangesItem",
    "ArnArray",
    "AssumeRolePolicyChangeModel",
    "AuthenticationResponse",
    "AwsPrincipalModel",
    "AwsResourcePrincipalModel",
    "CancelChangeModificationModel",
    "ChangeGeneratorModel",
    "ChangeGeneratorModelArray",
    "ChangeGeneratorModelArrayChangesItem",
    "ChangeGeneratorModelGeneratorType",
    "ChangeGeneratorModelPrincipal",
    "ChangeGeneratorModelResourceArn",
    "ChangeModel",
    "ChangeModelArray",
    "ChangeModelArrayChangesItem",
    "ChangeModelPrincipal",
    "ChangeModelStatus",
    "ChangeRequestStatusModificationModel",
    "CloudAccountModel",
    "CloudAccountModelArray",
    "CloudAccountModelEnvironment",
    "CloudAccountModelStatus",
    "CloudAccountModelType",
    "CloudTrailDetailsModel",
    "CloudTrailError",
    "CloudTrailErrorArray",
    "CommentModel",
    "CommentRequestModificationModel",
    "CreateCloneRequestResponse",
    "CrudChangeGeneratorModel",
    "CustomIamChangeGeneratorModel",
    "DataTableResponse",
    "EligibleRolesModel",
    "EligibleRolesModelArray",
    "ExtendedAwsPrincipalModel",
    "ExtendedRequestModel",
    "GenericChangeGeneratorModel",
    "GenericChangeGeneratorModelResourceArn",
    "GenericFileChangeModel",
    "GenericFileChangeModelEncoding",
    "HoneybeeAwsResourceTemplatePrincipalModel",
    "InlinePolicyChangeModel",
    "LoginAttemptModel",
    "ManagedPolicyChangeModel",
    "ManagedPolicyResourceChangeModel",
    "MoveToPendingRequestModificationModel",
    "PermissionsBoundaryChangeModel",
    "PolicyCheckModel",
    "PolicyCheckModelItem",
    "PolicyModel",
    "PolicyRequestModificationRequestModel",
    "PolicyRequestModificationRequestModelModificationModel",
    "PolicyRequestModificationRequestModelModificationModel_AddComment",
    "PolicyRequestModificationRequestModelModificationModel_UpdateChange",
    "PolicyRequestModificationResponseModel",
    "PolicyRequestModificationResponseModelActionResultsItem",
    "PolicyStatement",
    "PostGenerateChangesResponse",
    "PrincipalModel",
    "PrincipalModelPrincipalType",
    "RegistrationAttemptModel",
    "RequestCreationResponse",
    "RequestModel",
    "RequestModelPrincipal",
    "RequestModelRequestStatus",
    "RequestModificationBaseModel",
    "RequestModificationBaseModelCommand",
    "ResourceModel",
    "ResourcePolicyChangeModel",
    "ResourceTagChangeModel",
    "ResourceTagChangeModelTagAction",
    "S3ChangeGeneratorModel",
    "S3ChangeGeneratorModelResourceArn",
    "S3DetailsModel",
    "S3Error",
    "S3ErrorArray",
    "ServiceControlPolicyArrayModel",
    "ServiceControlPolicyDetailsModel",
    "ServiceControlPolicyModel",
    "ServiceControlPolicyTargetModel",
    "SesChangeGeneratorModel",
    "SnsChangeGeneratorModel",
    "SqsChangeGeneratorModel",
    "UpdateChangeModificationModel",
    "UserManagementModel",
    "UserManagementModelUserManagementAction",
    "UserModel",
    "WebResponse",
    "WebResponseData",
    "WebResponseStatus",
]
