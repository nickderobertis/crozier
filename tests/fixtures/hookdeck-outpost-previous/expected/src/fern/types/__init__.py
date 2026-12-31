



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .api_error_response import ApiErrorResponse
    from .api_error_response_data import ApiErrorResponseData
    from .attempt import Attempt
    from .attempt_event import AttemptEvent
    from .attempt_paginated_result import AttemptPaginatedResult
    from .attempt_status import AttemptStatus
    from .aws_kinesis_config import AwsKinesisConfig
    from .aws_kinesis_config_update import AwsKinesisConfigUpdate
    from .aws_kinesis_credentials import AwsKinesisCredentials
    from .aws_kinesis_credentials_update import AwsKinesisCredentialsUpdate
    from .awss3config import Awss3Config
    from .awss3config_update import Awss3ConfigUpdate
    from .awss3credentials import Awss3Credentials
    from .awss3credentials_update import Awss3CredentialsUpdate
    from .awssqs_config import AwssqsConfig
    from .awssqs_config_update import AwssqsConfigUpdate
    from .awssqs_credentials import AwssqsCredentials
    from .awssqs_credentials_update import AwssqsCredentialsUpdate
    from .azure_service_bus_config import AzureServiceBusConfig
    from .azure_service_bus_config_update import AzureServiceBusConfigUpdate
    from .azure_service_bus_credentials import AzureServiceBusCredentials
    from .azure_service_bus_credentials_update import AzureServiceBusCredentialsUpdate
    from .bad_request import BadRequest
    from .destination import (
        Destination,
        Destination_AwsKinesis,
        Destination_AwsS3,
        Destination_AwsSqs,
        Destination_AzureServicebus,
        Destination_GcpPubsub,
        Destination_Hookdeck,
        Destination_Kafka,
        Destination_Rabbitmq,
        Destination_Webhook,
    )
    from .destination_aws_kinesis import DestinationAwsKinesis
    from .destination_awss3 import DestinationAwss3
    from .destination_awssqs import DestinationAwssqs
    from .destination_azure_service_bus import DestinationAzureServiceBus
    from .destination_create import (
        DestinationCreate,
        DestinationCreate_AwsKinesis,
        DestinationCreate_AwsS3,
        DestinationCreate_AwsSqs,
        DestinationCreate_AzureServicebus,
        DestinationCreate_GcpPubsub,
        DestinationCreate_Hookdeck,
        DestinationCreate_Kafka,
        DestinationCreate_Rabbitmq,
        DestinationCreate_Webhook,
    )
    from .destination_create_aws_kinesis import DestinationCreateAwsKinesis
    from .destination_create_awss3 import DestinationCreateAwss3
    from .destination_create_awssqs import DestinationCreateAwssqs
    from .destination_create_azure_service_bus import DestinationCreateAzureServiceBus
    from .destination_create_gcp_pub_sub import DestinationCreateGcpPubSub
    from .destination_create_hookdeck import DestinationCreateHookdeck
    from .destination_create_kafka import DestinationCreateKafka
    from .destination_create_rabbit_mq import DestinationCreateRabbitMq
    from .destination_create_webhook import DestinationCreateWebhook
    from .destination_gcp_pub_sub import DestinationGcpPubSub
    from .destination_hookdeck import DestinationHookdeck
    from .destination_kafka import DestinationKafka
    from .destination_rabbit_mq import DestinationRabbitMq
    from .destination_schema_field import DestinationSchemaField
    from .destination_schema_field_options_item import DestinationSchemaFieldOptionsItem
    from .destination_schema_field_type import DestinationSchemaFieldType
    from .destination_type import DestinationType
    from .destination_type_schema import DestinationTypeSchema
    from .destination_type_schema_setup_link import DestinationTypeSchemaSetupLink
    from .destination_update import (
        DestinationUpdate,
        DestinationUpdate_AwsKinesis,
        DestinationUpdate_AwsS3,
        DestinationUpdate_AwsSqs,
        DestinationUpdate_AzureServicebus,
        DestinationUpdate_GcpPubsub,
        DestinationUpdate_Hookdeck,
        DestinationUpdate_Kafka,
        DestinationUpdate_Rabbitmq,
        DestinationUpdate_Webhook,
    )
    from .destination_update_aws_kinesis import DestinationUpdateAwsKinesis
    from .destination_update_awss3 import DestinationUpdateAwss3
    from .destination_update_awssqs import DestinationUpdateAwssqs
    from .destination_update_azure_service_bus import DestinationUpdateAzureServiceBus
    from .destination_update_gcp_pub_sub import DestinationUpdateGcpPubSub
    from .destination_update_hookdeck import DestinationUpdateHookdeck
    from .destination_update_kafka import DestinationUpdateKafka
    from .destination_update_rabbit_mq import DestinationUpdateRabbitMq
    from .destination_update_webhook import DestinationUpdateWebhook
    from .destination_webhook import DestinationWebhook
    from .event import Event
    from .event_full import EventFull
    from .event_paginated_result import EventPaginatedResult
    from .event_summary import EventSummary
    from .filter import Filter
    from .gcp_pub_sub_config import GcpPubSubConfig
    from .gcp_pub_sub_config_update import GcpPubSubConfigUpdate
    from .gcp_pub_sub_credentials import GcpPubSubCredentials
    from .gcp_pub_sub_credentials_update import GcpPubSubCredentialsUpdate
    from .get_attempt_metrics_request_dimensions import GetAttemptMetricsRequestDimensions
    from .get_attempt_metrics_request_dimensions_one_item import GetAttemptMetricsRequestDimensionsOneItem
    from .get_attempt_metrics_request_dimensions_zero import GetAttemptMetricsRequestDimensionsZero
    from .get_attempt_metrics_request_filters_destination_type import GetAttemptMetricsRequestFiltersDestinationType
    from .get_attempt_metrics_request_filters_status import GetAttemptMetricsRequestFiltersStatus
    from .get_attempt_metrics_request_filters_status_one_item import GetAttemptMetricsRequestFiltersStatusOneItem
    from .get_attempt_metrics_request_filters_status_zero import GetAttemptMetricsRequestFiltersStatusZero
    from .get_event_metrics_request_dimensions import GetEventMetricsRequestDimensions
    from .get_event_metrics_request_dimensions_one_item import GetEventMetricsRequestDimensionsOneItem
    from .get_event_metrics_request_dimensions_zero import GetEventMetricsRequestDimensionsZero
    from .hookdeck_credentials import HookdeckCredentials
    from .hookdeck_credentials_update import HookdeckCredentialsUpdate
    from .internal_server_error_body import InternalServerErrorBody
    from .kafka_config import KafkaConfig
    from .kafka_config_sasl_mechanism import KafkaConfigSaslMechanism
    from .kafka_config_tls import KafkaConfigTls
    from .kafka_config_update import KafkaConfigUpdate
    from .kafka_config_update_sasl_mechanism import KafkaConfigUpdateSaslMechanism
    from .kafka_config_update_tls import KafkaConfigUpdateTls
    from .kafka_credentials import KafkaCredentials
    from .kafka_credentials_update import KafkaCredentialsUpdate
    from .list_attempts_request_destination_type import ListAttemptsRequestDestinationType
    from .list_tenant_destinations_request_type import ListTenantDestinationsRequestType
    from .managed_config import ManagedConfig
    from .metrics_data_point import MetricsDataPoint
    from .metrics_metadata import MetricsMetadata
    from .metrics_response import MetricsResponse
    from .not_found import NotFound
    from .not_implemented_error_body import NotImplementedErrorBody
    from .operator import Operator
    from .portal_redirect import PortalRedirect
    from .publish_response import PublishResponse
    from .rabbit_mq_config import RabbitMqConfig
    from .rabbit_mq_config_tls import RabbitMqConfigTls
    from .rabbit_mq_config_update import RabbitMqConfigUpdate
    from .rabbit_mq_config_update_tls import RabbitMqConfigUpdateTls
    from .rabbit_mq_credentials import RabbitMqCredentials
    from .rabbit_mq_credentials_update import RabbitMqCredentialsUpdate
    from .rate_limited import RateLimited
    from .seek_pagination import SeekPagination
    from .seek_pagination_dir import SeekPaginationDir
    from .success_response import SuccessResponse
    from .tenant import Tenant
    from .tenant_paginated_result import TenantPaginatedResult
    from .tenant_token import TenantToken
    from .timeout import Timeout
    from .topics import Topics
    from .topics_zero import TopicsZero
    from .unauthorized import Unauthorized
    from .webhook_config import WebhookConfig
    from .webhook_config_update import WebhookConfigUpdate
    from .webhook_credentials import WebhookCredentials
    from .webhook_credentials_update import WebhookCredentialsUpdate
_dynamic_imports: typing.Dict[str, str] = {
    "ApiErrorResponse": ".api_error_response",
    "ApiErrorResponseData": ".api_error_response_data",
    "Attempt": ".attempt",
    "AttemptEvent": ".attempt_event",
    "AttemptPaginatedResult": ".attempt_paginated_result",
    "AttemptStatus": ".attempt_status",
    "AwsKinesisConfig": ".aws_kinesis_config",
    "AwsKinesisConfigUpdate": ".aws_kinesis_config_update",
    "AwsKinesisCredentials": ".aws_kinesis_credentials",
    "AwsKinesisCredentialsUpdate": ".aws_kinesis_credentials_update",
    "Awss3Config": ".awss3config",
    "Awss3ConfigUpdate": ".awss3config_update",
    "Awss3Credentials": ".awss3credentials",
    "Awss3CredentialsUpdate": ".awss3credentials_update",
    "AwssqsConfig": ".awssqs_config",
    "AwssqsConfigUpdate": ".awssqs_config_update",
    "AwssqsCredentials": ".awssqs_credentials",
    "AwssqsCredentialsUpdate": ".awssqs_credentials_update",
    "AzureServiceBusConfig": ".azure_service_bus_config",
    "AzureServiceBusConfigUpdate": ".azure_service_bus_config_update",
    "AzureServiceBusCredentials": ".azure_service_bus_credentials",
    "AzureServiceBusCredentialsUpdate": ".azure_service_bus_credentials_update",
    "BadRequest": ".bad_request",
    "Destination": ".destination",
    "DestinationAwsKinesis": ".destination_aws_kinesis",
    "DestinationAwss3": ".destination_awss3",
    "DestinationAwssqs": ".destination_awssqs",
    "DestinationAzureServiceBus": ".destination_azure_service_bus",
    "DestinationCreate": ".destination_create",
    "DestinationCreateAwsKinesis": ".destination_create_aws_kinesis",
    "DestinationCreateAwss3": ".destination_create_awss3",
    "DestinationCreateAwssqs": ".destination_create_awssqs",
    "DestinationCreateAzureServiceBus": ".destination_create_azure_service_bus",
    "DestinationCreateGcpPubSub": ".destination_create_gcp_pub_sub",
    "DestinationCreateHookdeck": ".destination_create_hookdeck",
    "DestinationCreateKafka": ".destination_create_kafka",
    "DestinationCreateRabbitMq": ".destination_create_rabbit_mq",
    "DestinationCreateWebhook": ".destination_create_webhook",
    "DestinationCreate_AwsKinesis": ".destination_create",
    "DestinationCreate_AwsS3": ".destination_create",
    "DestinationCreate_AwsSqs": ".destination_create",
    "DestinationCreate_AzureServicebus": ".destination_create",
    "DestinationCreate_GcpPubsub": ".destination_create",
    "DestinationCreate_Hookdeck": ".destination_create",
    "DestinationCreate_Kafka": ".destination_create",
    "DestinationCreate_Rabbitmq": ".destination_create",
    "DestinationCreate_Webhook": ".destination_create",
    "DestinationGcpPubSub": ".destination_gcp_pub_sub",
    "DestinationHookdeck": ".destination_hookdeck",
    "DestinationKafka": ".destination_kafka",
    "DestinationRabbitMq": ".destination_rabbit_mq",
    "DestinationSchemaField": ".destination_schema_field",
    "DestinationSchemaFieldOptionsItem": ".destination_schema_field_options_item",
    "DestinationSchemaFieldType": ".destination_schema_field_type",
    "DestinationType": ".destination_type",
    "DestinationTypeSchema": ".destination_type_schema",
    "DestinationTypeSchemaSetupLink": ".destination_type_schema_setup_link",
    "DestinationUpdate": ".destination_update",
    "DestinationUpdateAwsKinesis": ".destination_update_aws_kinesis",
    "DestinationUpdateAwss3": ".destination_update_awss3",
    "DestinationUpdateAwssqs": ".destination_update_awssqs",
    "DestinationUpdateAzureServiceBus": ".destination_update_azure_service_bus",
    "DestinationUpdateGcpPubSub": ".destination_update_gcp_pub_sub",
    "DestinationUpdateHookdeck": ".destination_update_hookdeck",
    "DestinationUpdateKafka": ".destination_update_kafka",
    "DestinationUpdateRabbitMq": ".destination_update_rabbit_mq",
    "DestinationUpdateWebhook": ".destination_update_webhook",
    "DestinationUpdate_AwsKinesis": ".destination_update",
    "DestinationUpdate_AwsS3": ".destination_update",
    "DestinationUpdate_AwsSqs": ".destination_update",
    "DestinationUpdate_AzureServicebus": ".destination_update",
    "DestinationUpdate_GcpPubsub": ".destination_update",
    "DestinationUpdate_Hookdeck": ".destination_update",
    "DestinationUpdate_Kafka": ".destination_update",
    "DestinationUpdate_Rabbitmq": ".destination_update",
    "DestinationUpdate_Webhook": ".destination_update",
    "DestinationWebhook": ".destination_webhook",
    "Destination_AwsKinesis": ".destination",
    "Destination_AwsS3": ".destination",
    "Destination_AwsSqs": ".destination",
    "Destination_AzureServicebus": ".destination",
    "Destination_GcpPubsub": ".destination",
    "Destination_Hookdeck": ".destination",
    "Destination_Kafka": ".destination",
    "Destination_Rabbitmq": ".destination",
    "Destination_Webhook": ".destination",
    "Event": ".event",
    "EventFull": ".event_full",
    "EventPaginatedResult": ".event_paginated_result",
    "EventSummary": ".event_summary",
    "Filter": ".filter",
    "GcpPubSubConfig": ".gcp_pub_sub_config",
    "GcpPubSubConfigUpdate": ".gcp_pub_sub_config_update",
    "GcpPubSubCredentials": ".gcp_pub_sub_credentials",
    "GcpPubSubCredentialsUpdate": ".gcp_pub_sub_credentials_update",
    "GetAttemptMetricsRequestDimensions": ".get_attempt_metrics_request_dimensions",
    "GetAttemptMetricsRequestDimensionsOneItem": ".get_attempt_metrics_request_dimensions_one_item",
    "GetAttemptMetricsRequestDimensionsZero": ".get_attempt_metrics_request_dimensions_zero",
    "GetAttemptMetricsRequestFiltersDestinationType": ".get_attempt_metrics_request_filters_destination_type",
    "GetAttemptMetricsRequestFiltersStatus": ".get_attempt_metrics_request_filters_status",
    "GetAttemptMetricsRequestFiltersStatusOneItem": ".get_attempt_metrics_request_filters_status_one_item",
    "GetAttemptMetricsRequestFiltersStatusZero": ".get_attempt_metrics_request_filters_status_zero",
    "GetEventMetricsRequestDimensions": ".get_event_metrics_request_dimensions",
    "GetEventMetricsRequestDimensionsOneItem": ".get_event_metrics_request_dimensions_one_item",
    "GetEventMetricsRequestDimensionsZero": ".get_event_metrics_request_dimensions_zero",
    "HookdeckCredentials": ".hookdeck_credentials",
    "HookdeckCredentialsUpdate": ".hookdeck_credentials_update",
    "InternalServerErrorBody": ".internal_server_error_body",
    "KafkaConfig": ".kafka_config",
    "KafkaConfigSaslMechanism": ".kafka_config_sasl_mechanism",
    "KafkaConfigTls": ".kafka_config_tls",
    "KafkaConfigUpdate": ".kafka_config_update",
    "KafkaConfigUpdateSaslMechanism": ".kafka_config_update_sasl_mechanism",
    "KafkaConfigUpdateTls": ".kafka_config_update_tls",
    "KafkaCredentials": ".kafka_credentials",
    "KafkaCredentialsUpdate": ".kafka_credentials_update",
    "ListAttemptsRequestDestinationType": ".list_attempts_request_destination_type",
    "ListTenantDestinationsRequestType": ".list_tenant_destinations_request_type",
    "ManagedConfig": ".managed_config",
    "MetricsDataPoint": ".metrics_data_point",
    "MetricsMetadata": ".metrics_metadata",
    "MetricsResponse": ".metrics_response",
    "NotFound": ".not_found",
    "NotImplementedErrorBody": ".not_implemented_error_body",
    "Operator": ".operator",
    "PortalRedirect": ".portal_redirect",
    "PublishResponse": ".publish_response",
    "RabbitMqConfig": ".rabbit_mq_config",
    "RabbitMqConfigTls": ".rabbit_mq_config_tls",
    "RabbitMqConfigUpdate": ".rabbit_mq_config_update",
    "RabbitMqConfigUpdateTls": ".rabbit_mq_config_update_tls",
    "RabbitMqCredentials": ".rabbit_mq_credentials",
    "RabbitMqCredentialsUpdate": ".rabbit_mq_credentials_update",
    "RateLimited": ".rate_limited",
    "SeekPagination": ".seek_pagination",
    "SeekPaginationDir": ".seek_pagination_dir",
    "SuccessResponse": ".success_response",
    "Tenant": ".tenant",
    "TenantPaginatedResult": ".tenant_paginated_result",
    "TenantToken": ".tenant_token",
    "Timeout": ".timeout",
    "Topics": ".topics",
    "TopicsZero": ".topics_zero",
    "Unauthorized": ".unauthorized",
    "WebhookConfig": ".webhook_config",
    "WebhookConfigUpdate": ".webhook_config_update",
    "WebhookCredentials": ".webhook_credentials",
    "WebhookCredentialsUpdate": ".webhook_credentials_update",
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
    "ApiErrorResponse",
    "ApiErrorResponseData",
    "Attempt",
    "AttemptEvent",
    "AttemptPaginatedResult",
    "AttemptStatus",
    "AwsKinesisConfig",
    "AwsKinesisConfigUpdate",
    "AwsKinesisCredentials",
    "AwsKinesisCredentialsUpdate",
    "Awss3Config",
    "Awss3ConfigUpdate",
    "Awss3Credentials",
    "Awss3CredentialsUpdate",
    "AwssqsConfig",
    "AwssqsConfigUpdate",
    "AwssqsCredentials",
    "AwssqsCredentialsUpdate",
    "AzureServiceBusConfig",
    "AzureServiceBusConfigUpdate",
    "AzureServiceBusCredentials",
    "AzureServiceBusCredentialsUpdate",
    "BadRequest",
    "Destination",
    "DestinationAwsKinesis",
    "DestinationAwss3",
    "DestinationAwssqs",
    "DestinationAzureServiceBus",
    "DestinationCreate",
    "DestinationCreateAwsKinesis",
    "DestinationCreateAwss3",
    "DestinationCreateAwssqs",
    "DestinationCreateAzureServiceBus",
    "DestinationCreateGcpPubSub",
    "DestinationCreateHookdeck",
    "DestinationCreateKafka",
    "DestinationCreateRabbitMq",
    "DestinationCreateWebhook",
    "DestinationCreate_AwsKinesis",
    "DestinationCreate_AwsS3",
    "DestinationCreate_AwsSqs",
    "DestinationCreate_AzureServicebus",
    "DestinationCreate_GcpPubsub",
    "DestinationCreate_Hookdeck",
    "DestinationCreate_Kafka",
    "DestinationCreate_Rabbitmq",
    "DestinationCreate_Webhook",
    "DestinationGcpPubSub",
    "DestinationHookdeck",
    "DestinationKafka",
    "DestinationRabbitMq",
    "DestinationSchemaField",
    "DestinationSchemaFieldOptionsItem",
    "DestinationSchemaFieldType",
    "DestinationType",
    "DestinationTypeSchema",
    "DestinationTypeSchemaSetupLink",
    "DestinationUpdate",
    "DestinationUpdateAwsKinesis",
    "DestinationUpdateAwss3",
    "DestinationUpdateAwssqs",
    "DestinationUpdateAzureServiceBus",
    "DestinationUpdateGcpPubSub",
    "DestinationUpdateHookdeck",
    "DestinationUpdateKafka",
    "DestinationUpdateRabbitMq",
    "DestinationUpdateWebhook",
    "DestinationUpdate_AwsKinesis",
    "DestinationUpdate_AwsS3",
    "DestinationUpdate_AwsSqs",
    "DestinationUpdate_AzureServicebus",
    "DestinationUpdate_GcpPubsub",
    "DestinationUpdate_Hookdeck",
    "DestinationUpdate_Kafka",
    "DestinationUpdate_Rabbitmq",
    "DestinationUpdate_Webhook",
    "DestinationWebhook",
    "Destination_AwsKinesis",
    "Destination_AwsS3",
    "Destination_AwsSqs",
    "Destination_AzureServicebus",
    "Destination_GcpPubsub",
    "Destination_Hookdeck",
    "Destination_Kafka",
    "Destination_Rabbitmq",
    "Destination_Webhook",
    "Event",
    "EventFull",
    "EventPaginatedResult",
    "EventSummary",
    "Filter",
    "GcpPubSubConfig",
    "GcpPubSubConfigUpdate",
    "GcpPubSubCredentials",
    "GcpPubSubCredentialsUpdate",
    "GetAttemptMetricsRequestDimensions",
    "GetAttemptMetricsRequestDimensionsOneItem",
    "GetAttemptMetricsRequestDimensionsZero",
    "GetAttemptMetricsRequestFiltersDestinationType",
    "GetAttemptMetricsRequestFiltersStatus",
    "GetAttemptMetricsRequestFiltersStatusOneItem",
    "GetAttemptMetricsRequestFiltersStatusZero",
    "GetEventMetricsRequestDimensions",
    "GetEventMetricsRequestDimensionsOneItem",
    "GetEventMetricsRequestDimensionsZero",
    "HookdeckCredentials",
    "HookdeckCredentialsUpdate",
    "InternalServerErrorBody",
    "KafkaConfig",
    "KafkaConfigSaslMechanism",
    "KafkaConfigTls",
    "KafkaConfigUpdate",
    "KafkaConfigUpdateSaslMechanism",
    "KafkaConfigUpdateTls",
    "KafkaCredentials",
    "KafkaCredentialsUpdate",
    "ListAttemptsRequestDestinationType",
    "ListTenantDestinationsRequestType",
    "ManagedConfig",
    "MetricsDataPoint",
    "MetricsMetadata",
    "MetricsResponse",
    "NotFound",
    "NotImplementedErrorBody",
    "Operator",
    "PortalRedirect",
    "PublishResponse",
    "RabbitMqConfig",
    "RabbitMqConfigTls",
    "RabbitMqConfigUpdate",
    "RabbitMqConfigUpdateTls",
    "RabbitMqCredentials",
    "RabbitMqCredentialsUpdate",
    "RateLimited",
    "SeekPagination",
    "SeekPaginationDir",
    "SuccessResponse",
    "Tenant",
    "TenantPaginatedResult",
    "TenantToken",
    "Timeout",
    "Topics",
    "TopicsZero",
    "Unauthorized",
    "WebhookConfig",
    "WebhookConfigUpdate",
    "WebhookCredentials",
    "WebhookCredentialsUpdate",
]
