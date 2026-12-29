



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .action_combine import ActionCombine
    from .action_send import ActionSend
    from .action_send_config import ActionSendConfig
    from .add_action_alias_request import AddActionAliasRequest
    from .add_action_alias_request_config import AddActionAliasRequestConfig
    from .add_action_alias_request_config_type import AddActionAliasRequestConfigType
    from .add_action_alias_request_type import AddActionAliasRequestType
    from .add_action_combine_request import AddActionCombineRequest
    from .add_action_daemon_request import AddActionDaemonRequest
    from .add_action_daemon_request_config import AddActionDaemonRequestConfig
    from .add_action_daemon_request_type import AddActionDaemonRequestType
    from .add_action_forward_request import AddActionForwardRequest
    from .add_action_forward_request_config import AddActionForwardRequestConfig
    from .add_action_forward_request_config_type import AddActionForwardRequestConfigType
    from .add_action_forward_request_type import AddActionForwardRequestType
    from .add_action_reply_all_request import AddActionReplyAllRequest
    from .add_action_reply_all_request_config import AddActionReplyAllRequestConfig
    from .add_action_reply_all_request_config_type import AddActionReplyAllRequestConfigType
    from .add_action_reply_all_request_type import AddActionReplyAllRequestType
    from .add_action_reply_request import AddActionReplyRequest
    from .add_action_reply_request_config import AddActionReplyRequestConfig
    from .add_action_reply_request_config_type import AddActionReplyRequestConfigType
    from .add_action_reply_request_type import AddActionReplyRequestType
    from .add_action_response import AddActionResponse
    from .add_action_send_request import AddActionSendRequest
    from .add_action_send_request_config import AddActionSendRequestConfig
    from .add_action_send_request_config_type import AddActionSendRequestConfigType
    from .add_action_send_request_type import AddActionSendRequestType
    from .add_action_sms_request import AddActionSmsRequest
    from .add_action_sms_request_config import AddActionSmsRequestConfig
    from .add_action_sms_request_type import AddActionSmsRequestType
    from .add_action_webhook_request import AddActionWebhookRequest
    from .add_action_webhook_request_config import AddActionWebhookRequestConfig
    from .add_action_webhook_request_config_opts import AddActionWebhookRequestConfigOpts
    from .add_action_webhook_request_config_opts_method import AddActionWebhookRequestConfigOptsMethod
    from .add_action_webhook_request_type import AddActionWebhookRequestType
    from .add_email_verification_request import AddEmailVerificationRequest
    from .add_key_response import AddKeyResponse
    from .add_sms_verification_request import AddSmsVerificationRequest
    from .add_trigger_request import AddTriggerRequest
    from .add_trigger_request_criteria import AddTriggerRequestCriteria
    from .add_trigger_response import AddTriggerResponse
    from .add_verification_response import AddVerificationResponse
    from .add_workflow_request import AddWorkflowRequest
    from .address import Address
    from .check_domain_verify import CheckDomainVerify
    from .criteria import Criteria
    from .criteria_operand import CriteriaOperand
    from .domain_response import DomainResponse
    from .domain_response_records_item import DomainResponseRecordsItem
    from .error_response import ErrorResponse
    from .get_all_actions_response import GetAllActionsResponse
    from .get_all_actions_response_list_item import GetAllActionsResponseListItem
    from .get_all_addresses_response import GetAllAddressesResponse
    from .get_all_domains_response import GetAllDomainsResponse
    from .get_all_inputs_response import GetAllInputsResponse
    from .get_all_integrations_response import GetAllIntegrationsResponse
    from .get_all_keys_response import GetAllKeysResponse
    from .get_all_triggers_response import GetAllTriggersResponse
    from .get_all_verifications_response import GetAllVerificationsResponse
    from .get_all_verifications_response_list_item import (
        GetAllVerificationsResponseListItem,
        GetAllVerificationsResponseListItem_Email,
        GetAllVerificationsResponseListItem_Sms,
    )
    from .get_all_workflows_response import GetAllWorkflowsResponse
    from .get_all_workspaces_response import GetAllWorkspacesResponse
    from .integration import Integration
    from .integration_type import IntegrationType
    from .key import Key
    from .mailscript_email_input import MailscriptEmailInput
    from .mailscript_email_input_type import MailscriptEmailInputType
    from .trigger import Trigger
    from .user import User
    from .verification_email import VerificationEmail
    from .verification_sms import VerificationSms
    from .verify_email_request import VerifyEmailRequest
    from .verify_sms_request import VerifySmsRequest
    from .workflow import Workflow
    from .workspace import Workspace
_dynamic_imports: typing.Dict[str, str] = {
    "ActionCombine": ".action_combine",
    "ActionSend": ".action_send",
    "ActionSendConfig": ".action_send_config",
    "AddActionAliasRequest": ".add_action_alias_request",
    "AddActionAliasRequestConfig": ".add_action_alias_request_config",
    "AddActionAliasRequestConfigType": ".add_action_alias_request_config_type",
    "AddActionAliasRequestType": ".add_action_alias_request_type",
    "AddActionCombineRequest": ".add_action_combine_request",
    "AddActionDaemonRequest": ".add_action_daemon_request",
    "AddActionDaemonRequestConfig": ".add_action_daemon_request_config",
    "AddActionDaemonRequestType": ".add_action_daemon_request_type",
    "AddActionForwardRequest": ".add_action_forward_request",
    "AddActionForwardRequestConfig": ".add_action_forward_request_config",
    "AddActionForwardRequestConfigType": ".add_action_forward_request_config_type",
    "AddActionForwardRequestType": ".add_action_forward_request_type",
    "AddActionReplyAllRequest": ".add_action_reply_all_request",
    "AddActionReplyAllRequestConfig": ".add_action_reply_all_request_config",
    "AddActionReplyAllRequestConfigType": ".add_action_reply_all_request_config_type",
    "AddActionReplyAllRequestType": ".add_action_reply_all_request_type",
    "AddActionReplyRequest": ".add_action_reply_request",
    "AddActionReplyRequestConfig": ".add_action_reply_request_config",
    "AddActionReplyRequestConfigType": ".add_action_reply_request_config_type",
    "AddActionReplyRequestType": ".add_action_reply_request_type",
    "AddActionResponse": ".add_action_response",
    "AddActionSendRequest": ".add_action_send_request",
    "AddActionSendRequestConfig": ".add_action_send_request_config",
    "AddActionSendRequestConfigType": ".add_action_send_request_config_type",
    "AddActionSendRequestType": ".add_action_send_request_type",
    "AddActionSmsRequest": ".add_action_sms_request",
    "AddActionSmsRequestConfig": ".add_action_sms_request_config",
    "AddActionSmsRequestType": ".add_action_sms_request_type",
    "AddActionWebhookRequest": ".add_action_webhook_request",
    "AddActionWebhookRequestConfig": ".add_action_webhook_request_config",
    "AddActionWebhookRequestConfigOpts": ".add_action_webhook_request_config_opts",
    "AddActionWebhookRequestConfigOptsMethod": ".add_action_webhook_request_config_opts_method",
    "AddActionWebhookRequestType": ".add_action_webhook_request_type",
    "AddEmailVerificationRequest": ".add_email_verification_request",
    "AddKeyResponse": ".add_key_response",
    "AddSmsVerificationRequest": ".add_sms_verification_request",
    "AddTriggerRequest": ".add_trigger_request",
    "AddTriggerRequestCriteria": ".add_trigger_request_criteria",
    "AddTriggerResponse": ".add_trigger_response",
    "AddVerificationResponse": ".add_verification_response",
    "AddWorkflowRequest": ".add_workflow_request",
    "Address": ".address",
    "CheckDomainVerify": ".check_domain_verify",
    "Criteria": ".criteria",
    "CriteriaOperand": ".criteria_operand",
    "DomainResponse": ".domain_response",
    "DomainResponseRecordsItem": ".domain_response_records_item",
    "ErrorResponse": ".error_response",
    "GetAllActionsResponse": ".get_all_actions_response",
    "GetAllActionsResponseListItem": ".get_all_actions_response_list_item",
    "GetAllAddressesResponse": ".get_all_addresses_response",
    "GetAllDomainsResponse": ".get_all_domains_response",
    "GetAllInputsResponse": ".get_all_inputs_response",
    "GetAllIntegrationsResponse": ".get_all_integrations_response",
    "GetAllKeysResponse": ".get_all_keys_response",
    "GetAllTriggersResponse": ".get_all_triggers_response",
    "GetAllVerificationsResponse": ".get_all_verifications_response",
    "GetAllVerificationsResponseListItem": ".get_all_verifications_response_list_item",
    "GetAllVerificationsResponseListItem_Email": ".get_all_verifications_response_list_item",
    "GetAllVerificationsResponseListItem_Sms": ".get_all_verifications_response_list_item",
    "GetAllWorkflowsResponse": ".get_all_workflows_response",
    "GetAllWorkspacesResponse": ".get_all_workspaces_response",
    "Integration": ".integration",
    "IntegrationType": ".integration_type",
    "Key": ".key",
    "MailscriptEmailInput": ".mailscript_email_input",
    "MailscriptEmailInputType": ".mailscript_email_input_type",
    "Trigger": ".trigger",
    "User": ".user",
    "VerificationEmail": ".verification_email",
    "VerificationSms": ".verification_sms",
    "VerifyEmailRequest": ".verify_email_request",
    "VerifySmsRequest": ".verify_sms_request",
    "Workflow": ".workflow",
    "Workspace": ".workspace",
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
    "ActionCombine",
    "ActionSend",
    "ActionSendConfig",
    "AddActionAliasRequest",
    "AddActionAliasRequestConfig",
    "AddActionAliasRequestConfigType",
    "AddActionAliasRequestType",
    "AddActionCombineRequest",
    "AddActionDaemonRequest",
    "AddActionDaemonRequestConfig",
    "AddActionDaemonRequestType",
    "AddActionForwardRequest",
    "AddActionForwardRequestConfig",
    "AddActionForwardRequestConfigType",
    "AddActionForwardRequestType",
    "AddActionReplyAllRequest",
    "AddActionReplyAllRequestConfig",
    "AddActionReplyAllRequestConfigType",
    "AddActionReplyAllRequestType",
    "AddActionReplyRequest",
    "AddActionReplyRequestConfig",
    "AddActionReplyRequestConfigType",
    "AddActionReplyRequestType",
    "AddActionResponse",
    "AddActionSendRequest",
    "AddActionSendRequestConfig",
    "AddActionSendRequestConfigType",
    "AddActionSendRequestType",
    "AddActionSmsRequest",
    "AddActionSmsRequestConfig",
    "AddActionSmsRequestType",
    "AddActionWebhookRequest",
    "AddActionWebhookRequestConfig",
    "AddActionWebhookRequestConfigOpts",
    "AddActionWebhookRequestConfigOptsMethod",
    "AddActionWebhookRequestType",
    "AddEmailVerificationRequest",
    "AddKeyResponse",
    "AddSmsVerificationRequest",
    "AddTriggerRequest",
    "AddTriggerRequestCriteria",
    "AddTriggerResponse",
    "AddVerificationResponse",
    "AddWorkflowRequest",
    "Address",
    "CheckDomainVerify",
    "Criteria",
    "CriteriaOperand",
    "DomainResponse",
    "DomainResponseRecordsItem",
    "ErrorResponse",
    "GetAllActionsResponse",
    "GetAllActionsResponseListItem",
    "GetAllAddressesResponse",
    "GetAllDomainsResponse",
    "GetAllInputsResponse",
    "GetAllIntegrationsResponse",
    "GetAllKeysResponse",
    "GetAllTriggersResponse",
    "GetAllVerificationsResponse",
    "GetAllVerificationsResponseListItem",
    "GetAllVerificationsResponseListItem_Email",
    "GetAllVerificationsResponseListItem_Sms",
    "GetAllWorkflowsResponse",
    "GetAllWorkspacesResponse",
    "Integration",
    "IntegrationType",
    "Key",
    "MailscriptEmailInput",
    "MailscriptEmailInputType",
    "Trigger",
    "User",
    "VerificationEmail",
    "VerificationSms",
    "VerifyEmailRequest",
    "VerifySmsRequest",
    "Workflow",
    "Workspace",
]
