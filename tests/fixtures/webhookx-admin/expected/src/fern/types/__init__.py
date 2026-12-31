



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .attempt import Attempt
    from .attempt_error_code import AttemptErrorCode
    from .attempt_request import AttemptRequest
    from .attempt_response import AttemptResponse
    from .attempt_status import AttemptStatus
    from .attempt_trigger_mode import AttemptTriggerMode
    from .basic_auth_plugin_configuration import BasicAuthPluginConfiguration
    from .connect_auth_plugin_configuration import (
        ConnectAuthPluginConfiguration,
        ConnectAuthPluginConfiguration_Github,
        ConnectAuthPluginConfiguration_Gitlab,
        ConnectAuthPluginConfiguration_Okta,
        ConnectAuthPluginConfiguration_Openai,
        ConnectAuthPluginConfiguration_Slack,
        ConnectAuthPluginConfiguration_Stripe,
        ConnectAuthPluginConfiguration_Zendesk,
    )
    from .cursor_pagination import CursorPagination
    from .endpoint import Endpoint
    from .endpoint_request import EndpointRequest
    from .endpoint_request_method import EndpointRequestMethod
    from .endpoint_retry import EndpointRetry
    from .endpoint_retry_config import EndpointRetryConfig
    from .endpoint_retry_strategy import EndpointRetryStrategy
    from .event import Event
    from .event_validation_plugin_configuration import EventValidationPluginConfiguration
    from .event_validation_plugin_configuration_version import EventValidationPluginConfigurationVersion
    from .function_plugin_configuration import FunctionPluginConfiguration
    from .get_license_response import GetLicenseResponse
    from .get_response import GetResponse
    from .get_workspaces_request_created_at import GetWorkspacesRequestCreatedAt
    from .get_workspaces_request_created_at_gt import GetWorkspacesRequestCreatedAtGt
    from .get_workspaces_ws_id_attempts_request_attempted_at import GetWorkspacesWsIdAttemptsRequestAttemptedAt
    from .get_workspaces_ws_id_attempts_request_attempted_at_gt import GetWorkspacesWsIdAttemptsRequestAttemptedAtGt
    from .get_workspaces_ws_id_attempts_request_created_at import GetWorkspacesWsIdAttemptsRequestCreatedAt
    from .get_workspaces_ws_id_attempts_request_created_at_gt import GetWorkspacesWsIdAttemptsRequestCreatedAtGt
    from .get_workspaces_ws_id_endpoints_request_created_at import GetWorkspacesWsIdEndpointsRequestCreatedAt
    from .get_workspaces_ws_id_endpoints_request_created_at_gt import GetWorkspacesWsIdEndpointsRequestCreatedAtGt
    from .get_workspaces_ws_id_events_request_created_at import GetWorkspacesWsIdEventsRequestCreatedAt
    from .get_workspaces_ws_id_events_request_created_at_gt import GetWorkspacesWsIdEventsRequestCreatedAtGt
    from .get_workspaces_ws_id_events_request_ingested_at import GetWorkspacesWsIdEventsRequestIngestedAt
    from .get_workspaces_ws_id_events_request_ingested_at_gt import GetWorkspacesWsIdEventsRequestIngestedAtGt
    from .get_workspaces_ws_id_plugins_request_created_at import GetWorkspacesWsIdPluginsRequestCreatedAt
    from .get_workspaces_ws_id_plugins_request_created_at_gt import GetWorkspacesWsIdPluginsRequestCreatedAtGt
    from .get_workspaces_ws_id_sources_request_created_at import GetWorkspacesWsIdSourcesRequestCreatedAt
    from .get_workspaces_ws_id_sources_request_created_at_gt import GetWorkspacesWsIdSourcesRequestCreatedAtGt
    from .git_hub_provider_config import GitHubProviderConfig
    from .gitlab_provider_config import GitlabProviderConfig
    from .hmac_auth_plugin_configuration import HmacAuthPluginConfiguration
    from .hmac_auth_plugin_configuration_encoding import HmacAuthPluginConfigurationEncoding
    from .hmac_auth_plugin_configuration_hash import HmacAuthPluginConfigurationHash
    from .http_source_config import HttpSourceConfig
    from .http_source_config_methods_item import HttpSourceConfigMethodsItem
    from .http_source_config_response import HttpSourceConfigResponse
    from .key_auth_plugin_configuration import KeyAuthPluginConfiguration
    from .key_auth_plugin_configuration_param_locations_item import KeyAuthPluginConfigurationParamLocationsItem
    from .metadata import Metadata
    from .offset_pagination import OffsetPagination
    from .okta_provider_config import OktaProviderConfig
    from .okta_provider_config_provider_config import OktaProviderConfigProviderConfig
    from .open_ai_provider_config import OpenAiProviderConfig
    from .plugin import Plugin
    from .rate_limit import RateLimit
    from .secret_provider_config import SecretProviderConfig
    from .secret_provider_config_provider_config import SecretProviderConfigProviderConfig
    from .secret_with_tolerance_provider_config import SecretWithToleranceProviderConfig
    from .secret_with_tolerance_provider_config_provider_config import SecretWithToleranceProviderConfigProviderConfig
    from .slack_provider_config import SlackProviderConfig
    from .source import Source
    from .source_config import SourceConfig
    from .source_type import SourceType
    from .stripe_provider_config import StripeProviderConfig
    from .wasm_plugin_configuration import WasmPluginConfiguration
    from .webhookx_signature_plugin_configuration import WebhookxSignaturePluginConfiguration
    from .workspace import Workspace
    from .x_provider_config import XProviderConfig
    from .zendesk_provider_config import ZendeskProviderConfig
_dynamic_imports: typing.Dict[str, str] = {
    "Attempt": ".attempt",
    "AttemptErrorCode": ".attempt_error_code",
    "AttemptRequest": ".attempt_request",
    "AttemptResponse": ".attempt_response",
    "AttemptStatus": ".attempt_status",
    "AttemptTriggerMode": ".attempt_trigger_mode",
    "BasicAuthPluginConfiguration": ".basic_auth_plugin_configuration",
    "ConnectAuthPluginConfiguration": ".connect_auth_plugin_configuration",
    "ConnectAuthPluginConfiguration_Github": ".connect_auth_plugin_configuration",
    "ConnectAuthPluginConfiguration_Gitlab": ".connect_auth_plugin_configuration",
    "ConnectAuthPluginConfiguration_Okta": ".connect_auth_plugin_configuration",
    "ConnectAuthPluginConfiguration_Openai": ".connect_auth_plugin_configuration",
    "ConnectAuthPluginConfiguration_Slack": ".connect_auth_plugin_configuration",
    "ConnectAuthPluginConfiguration_Stripe": ".connect_auth_plugin_configuration",
    "ConnectAuthPluginConfiguration_Zendesk": ".connect_auth_plugin_configuration",
    "CursorPagination": ".cursor_pagination",
    "Endpoint": ".endpoint",
    "EndpointRequest": ".endpoint_request",
    "EndpointRequestMethod": ".endpoint_request_method",
    "EndpointRetry": ".endpoint_retry",
    "EndpointRetryConfig": ".endpoint_retry_config",
    "EndpointRetryStrategy": ".endpoint_retry_strategy",
    "Event": ".event",
    "EventValidationPluginConfiguration": ".event_validation_plugin_configuration",
    "EventValidationPluginConfigurationVersion": ".event_validation_plugin_configuration_version",
    "FunctionPluginConfiguration": ".function_plugin_configuration",
    "GetLicenseResponse": ".get_license_response",
    "GetResponse": ".get_response",
    "GetWorkspacesRequestCreatedAt": ".get_workspaces_request_created_at",
    "GetWorkspacesRequestCreatedAtGt": ".get_workspaces_request_created_at_gt",
    "GetWorkspacesWsIdAttemptsRequestAttemptedAt": ".get_workspaces_ws_id_attempts_request_attempted_at",
    "GetWorkspacesWsIdAttemptsRequestAttemptedAtGt": ".get_workspaces_ws_id_attempts_request_attempted_at_gt",
    "GetWorkspacesWsIdAttemptsRequestCreatedAt": ".get_workspaces_ws_id_attempts_request_created_at",
    "GetWorkspacesWsIdAttemptsRequestCreatedAtGt": ".get_workspaces_ws_id_attempts_request_created_at_gt",
    "GetWorkspacesWsIdEndpointsRequestCreatedAt": ".get_workspaces_ws_id_endpoints_request_created_at",
    "GetWorkspacesWsIdEndpointsRequestCreatedAtGt": ".get_workspaces_ws_id_endpoints_request_created_at_gt",
    "GetWorkspacesWsIdEventsRequestCreatedAt": ".get_workspaces_ws_id_events_request_created_at",
    "GetWorkspacesWsIdEventsRequestCreatedAtGt": ".get_workspaces_ws_id_events_request_created_at_gt",
    "GetWorkspacesWsIdEventsRequestIngestedAt": ".get_workspaces_ws_id_events_request_ingested_at",
    "GetWorkspacesWsIdEventsRequestIngestedAtGt": ".get_workspaces_ws_id_events_request_ingested_at_gt",
    "GetWorkspacesWsIdPluginsRequestCreatedAt": ".get_workspaces_ws_id_plugins_request_created_at",
    "GetWorkspacesWsIdPluginsRequestCreatedAtGt": ".get_workspaces_ws_id_plugins_request_created_at_gt",
    "GetWorkspacesWsIdSourcesRequestCreatedAt": ".get_workspaces_ws_id_sources_request_created_at",
    "GetWorkspacesWsIdSourcesRequestCreatedAtGt": ".get_workspaces_ws_id_sources_request_created_at_gt",
    "GitHubProviderConfig": ".git_hub_provider_config",
    "GitlabProviderConfig": ".gitlab_provider_config",
    "HmacAuthPluginConfiguration": ".hmac_auth_plugin_configuration",
    "HmacAuthPluginConfigurationEncoding": ".hmac_auth_plugin_configuration_encoding",
    "HmacAuthPluginConfigurationHash": ".hmac_auth_plugin_configuration_hash",
    "HttpSourceConfig": ".http_source_config",
    "HttpSourceConfigMethodsItem": ".http_source_config_methods_item",
    "HttpSourceConfigResponse": ".http_source_config_response",
    "KeyAuthPluginConfiguration": ".key_auth_plugin_configuration",
    "KeyAuthPluginConfigurationParamLocationsItem": ".key_auth_plugin_configuration_param_locations_item",
    "Metadata": ".metadata",
    "OffsetPagination": ".offset_pagination",
    "OktaProviderConfig": ".okta_provider_config",
    "OktaProviderConfigProviderConfig": ".okta_provider_config_provider_config",
    "OpenAiProviderConfig": ".open_ai_provider_config",
    "Plugin": ".plugin",
    "RateLimit": ".rate_limit",
    "SecretProviderConfig": ".secret_provider_config",
    "SecretProviderConfigProviderConfig": ".secret_provider_config_provider_config",
    "SecretWithToleranceProviderConfig": ".secret_with_tolerance_provider_config",
    "SecretWithToleranceProviderConfigProviderConfig": ".secret_with_tolerance_provider_config_provider_config",
    "SlackProviderConfig": ".slack_provider_config",
    "Source": ".source",
    "SourceConfig": ".source_config",
    "SourceType": ".source_type",
    "StripeProviderConfig": ".stripe_provider_config",
    "WasmPluginConfiguration": ".wasm_plugin_configuration",
    "WebhookxSignaturePluginConfiguration": ".webhookx_signature_plugin_configuration",
    "Workspace": ".workspace",
    "XProviderConfig": ".x_provider_config",
    "ZendeskProviderConfig": ".zendesk_provider_config",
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
    "Attempt",
    "AttemptErrorCode",
    "AttemptRequest",
    "AttemptResponse",
    "AttemptStatus",
    "AttemptTriggerMode",
    "BasicAuthPluginConfiguration",
    "ConnectAuthPluginConfiguration",
    "ConnectAuthPluginConfiguration_Github",
    "ConnectAuthPluginConfiguration_Gitlab",
    "ConnectAuthPluginConfiguration_Okta",
    "ConnectAuthPluginConfiguration_Openai",
    "ConnectAuthPluginConfiguration_Slack",
    "ConnectAuthPluginConfiguration_Stripe",
    "ConnectAuthPluginConfiguration_Zendesk",
    "CursorPagination",
    "Endpoint",
    "EndpointRequest",
    "EndpointRequestMethod",
    "EndpointRetry",
    "EndpointRetryConfig",
    "EndpointRetryStrategy",
    "Event",
    "EventValidationPluginConfiguration",
    "EventValidationPluginConfigurationVersion",
    "FunctionPluginConfiguration",
    "GetLicenseResponse",
    "GetResponse",
    "GetWorkspacesRequestCreatedAt",
    "GetWorkspacesRequestCreatedAtGt",
    "GetWorkspacesWsIdAttemptsRequestAttemptedAt",
    "GetWorkspacesWsIdAttemptsRequestAttemptedAtGt",
    "GetWorkspacesWsIdAttemptsRequestCreatedAt",
    "GetWorkspacesWsIdAttemptsRequestCreatedAtGt",
    "GetWorkspacesWsIdEndpointsRequestCreatedAt",
    "GetWorkspacesWsIdEndpointsRequestCreatedAtGt",
    "GetWorkspacesWsIdEventsRequestCreatedAt",
    "GetWorkspacesWsIdEventsRequestCreatedAtGt",
    "GetWorkspacesWsIdEventsRequestIngestedAt",
    "GetWorkspacesWsIdEventsRequestIngestedAtGt",
    "GetWorkspacesWsIdPluginsRequestCreatedAt",
    "GetWorkspacesWsIdPluginsRequestCreatedAtGt",
    "GetWorkspacesWsIdSourcesRequestCreatedAt",
    "GetWorkspacesWsIdSourcesRequestCreatedAtGt",
    "GitHubProviderConfig",
    "GitlabProviderConfig",
    "HmacAuthPluginConfiguration",
    "HmacAuthPluginConfigurationEncoding",
    "HmacAuthPluginConfigurationHash",
    "HttpSourceConfig",
    "HttpSourceConfigMethodsItem",
    "HttpSourceConfigResponse",
    "KeyAuthPluginConfiguration",
    "KeyAuthPluginConfigurationParamLocationsItem",
    "Metadata",
    "OffsetPagination",
    "OktaProviderConfig",
    "OktaProviderConfigProviderConfig",
    "OpenAiProviderConfig",
    "Plugin",
    "RateLimit",
    "SecretProviderConfig",
    "SecretProviderConfigProviderConfig",
    "SecretWithToleranceProviderConfig",
    "SecretWithToleranceProviderConfigProviderConfig",
    "SlackProviderConfig",
    "Source",
    "SourceConfig",
    "SourceType",
    "StripeProviderConfig",
    "WasmPluginConfiguration",
    "WebhookxSignaturePluginConfiguration",
    "Workspace",
    "XProviderConfig",
    "ZendeskProviderConfig",
]
