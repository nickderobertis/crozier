

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ManagedConfig(UniversalBaseModel):
    """
    Managed configuration values for Outpost Cloud.
    This API is available only on the managed version.
    Self-hosted deployments configure these values using environment variables.
    """

    alert_auto_disable_destination: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ALERT_AUTO_DISABLE_DESTINATION"),
        pydantic.Field(
            alias="ALERT_AUTO_DISABLE_DESTINATION",
            description='If "true", automatically disables a destination once ALERT_CONSECUTIVE_FAILURE_COUNT is reached. Has no effect when consecutive-failure alerting is disabled.',
        ),
    ] = None
    """
    If "true", automatically disables a destination once ALERT_CONSECUTIVE_FAILURE_COUNT is reached. Has no effect when consecutive-failure alerting is disabled.
    """

    alert_consecutive_failure_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ALERT_CONSECUTIVE_FAILURE_COUNT"),
        pydantic.Field(
            alias="ALERT_CONSECUTIVE_FAILURE_COUNT",
            description='Consecutive delivery failures before alerting on a destination (and disabling it when ALERT_AUTO_DISABLE_DESTINATION is "true"). Omit for the default of 100; set to an empty string to disable consecutive-failure alerting entirely.',
        ),
    ] = None
    """
    Consecutive delivery failures before alerting on a destination (and disabling it when ALERT_AUTO_DISABLE_DESTINATION is "true"). Omit for the default of 100; set to an empty string to disable consecutive-failure alerting entirely.
    """

    alert_exhausted_retries_window_seconds: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ALERT_EXHAUSTED_RETRIES_WINDOW_SECONDS"),
        pydantic.Field(
            alias="ALERT_EXHAUSTED_RETRIES_WINDOW_SECONDS",
            description='Suppression window in seconds for exhausted_retries alerts: the first exhaustion per destination alerts and subsequent ones within the window are suppressed ("0" = no suppression). Omit for the default of 3600; set to an empty string to disable exhausted_retries alerting entirely.',
        ),
    ] = None
    """
    Suppression window in seconds for exhausted_retries alerts: the first exhaustion per destination alerts and subsequent ones within the window are suppressed ("0" = no suppression). Omit for the default of 3600; set to an empty string to disable exhausted_retries alerting entirely.
    """

    delivery_timeout_seconds: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DELIVERY_TIMEOUT_SECONDS"),
        pydantic.Field(alias="DELIVERY_TIMEOUT_SECONDS"),
    ] = None
    destinations_aws_kinesis_metadata_in_payload: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_AWS_KINESIS_METADATA_IN_PAYLOAD"),
        pydantic.Field(alias="DESTINATIONS_AWS_KINESIS_METADATA_IN_PAYLOAD"),
    ] = None
    destinations_include_millisecond_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_INCLUDE_MILLISECOND_TIMESTAMP"),
        pydantic.Field(alias="DESTINATIONS_INCLUDE_MILLISECOND_TIMESTAMP"),
    ] = None
    destinations_webhook_compat_headers: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_WEBHOOK_COMPAT_HEADERS"),
        pydantic.Field(
            alias="DESTINATIONS_WEBHOOK_COMPAT_HEADERS",
            description='Additional headers sent with the compat signature, as comma-separated "name=template" pairs. Available variables: {{.EventID}}, {{.Topic}}, {{.Timestamp}}. Use "\\," for a literal comma in a template.',
        ),
    ] = None
    """
    Additional headers sent with the compat signature, as comma-separated "name=template" pairs. Available variables: {{.EventID}}, {{.Topic}}, {{.Timestamp}}. Use "\\," for a literal comma in a template.
    """

    destinations_webhook_compat_signature_algorithm: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_ALGORITHM"),
        pydantic.Field(
            alias="DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_ALGORITHM",
            description='Algorithm for the compat signature. Defaults to "hmac-sha256".',
        ),
    ] = None
    """
    Algorithm for the compat signature. Defaults to "hmac-sha256".
    """

    destinations_webhook_compat_signature_content_template: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_CONTENT_TEMPLATE"),
        pydantic.Field(
            alias="DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_CONTENT_TEMPLATE",
            description='Go template for the content signed by the compat signature. Same variables as DESTINATIONS_WEBHOOK_SIGNATURE_CONTENT_TEMPLATE. Defaults to "{{.Body}}".',
        ),
    ] = None
    """
    Go template for the content signed by the compat signature. Same variables as DESTINATIONS_WEBHOOK_SIGNATURE_CONTENT_TEMPLATE. Defaults to "{{.Body}}".
    """

    destinations_webhook_compat_signature_encoding: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_ENCODING"),
        pydantic.Field(
            alias="DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_ENCODING",
            description='Encoding for the compat signature ("hex" or "base64"). Defaults to "hex".',
        ),
    ] = None
    """
    Encoding for the compat signature ("hex" or "base64"). Defaults to "hex".
    """

    destinations_webhook_compat_signature_header_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_HEADER_NAME"),
        pydantic.Field(
            alias="DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_HEADER_NAME",
            description="Complete name of the compat signature header. Setting it sends a second signature, in a previous scheme, alongside the primary one.",
        ),
    ] = None
    """
    Complete name of the compat signature header. Setting it sends a second signature, in a previous scheme, alongside the primary one.
    """

    destinations_webhook_compat_signature_header_template: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_HEADER_TEMPLATE"),
        pydantic.Field(
            alias="DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_HEADER_TEMPLATE",
            description='Go template for the value of the compat signature header. Same variables as DESTINATIONS_WEBHOOK_SIGNATURE_HEADER_TEMPLATE. Defaults to "v0={{.Signatures | join ","}}".',
        ),
    ] = None
    """
    Go template for the value of the compat signature header. Same variables as DESTINATIONS_WEBHOOK_SIGNATURE_HEADER_TEMPLATE. Defaults to "v0={{.Signatures | join ","}}".
    """

    destinations_webhook_compat_signature_secret_encoding: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_SECRET_ENCODING"),
        pydantic.Field(
            alias="DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_SECRET_ENCODING",
            description='How the compat signature derives its HMAC key from the destination secret: "raw", "base64" or "hex". Defaults to "raw". A destination whose secret can\'t be decoded doesn\'t receive the compat signature.',
        ),
    ] = None
    """
    How the compat signature derives its HMAC key from the destination secret: "raw", "base64" or "hex". Defaults to "raw". A destination whose secret can't be decoded doesn't receive the compat signature.
    """

    destinations_webhook_compat_signature_secret_prefix: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_SECRET_PREFIX"),
        pydantic.Field(
            alias="DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_SECRET_PREFIX",
            description='Prefix stripped from the destination secret before decoding for the compat signature (e.g., "whsec_").',
        ),
    ] = None
    """
    Prefix stripped from the destination secret before decoding for the compat signature (e.g., "whsec_").
    """

    destinations_webhook_event_id_header_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_WEBHOOK_EVENT_ID_HEADER_NAME"),
        pydantic.Field(
            alias="DESTINATIONS_WEBHOOK_EVENT_ID_HEADER_NAME",
            description='Complete name of the event ID header. Unset uses the default "<prefix>event-id"; an explicit value pins that exact name; an empty string disables the header. Only applies to "default" mode.',
        ),
    ] = None
    """
    Complete name of the event ID header. Unset uses the default "<prefix>event-id"; an explicit value pins that exact name; an empty string disables the header. Only applies to "default" mode.
    """

    destinations_webhook_header_prefix: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_WEBHOOK_HEADER_PREFIX"),
        pydantic.Field(alias="DESTINATIONS_WEBHOOK_HEADER_PREFIX"),
    ] = None
    destinations_webhook_mode: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_WEBHOOK_MODE"),
        pydantic.Field(alias="DESTINATIONS_WEBHOOK_MODE"),
    ] = None
    destinations_webhook_proxy_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_WEBHOOK_PROXY_URL"),
        pydantic.Field(alias="DESTINATIONS_WEBHOOK_PROXY_URL"),
    ] = None
    destinations_webhook_signature_algorithm: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_WEBHOOK_SIGNATURE_ALGORITHM"),
        pydantic.Field(alias="DESTINATIONS_WEBHOOK_SIGNATURE_ALGORITHM"),
    ] = None
    destinations_webhook_signature_content_template: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_WEBHOOK_SIGNATURE_CONTENT_TEMPLATE"),
        pydantic.Field(alias="DESTINATIONS_WEBHOOK_SIGNATURE_CONTENT_TEMPLATE"),
    ] = None
    destinations_webhook_signature_encoding: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_WEBHOOK_SIGNATURE_ENCODING"),
        pydantic.Field(alias="DESTINATIONS_WEBHOOK_SIGNATURE_ENCODING"),
    ] = None
    destinations_webhook_signature_header_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_WEBHOOK_SIGNATURE_HEADER_NAME"),
        pydantic.Field(
            alias="DESTINATIONS_WEBHOOK_SIGNATURE_HEADER_NAME",
            description='Complete name of the signature header. Unset uses the default "<prefix>signature"; an explicit value pins that exact name; an empty string disables the header. Only applies to "default" mode.',
        ),
    ] = None
    """
    Complete name of the signature header. Unset uses the default "<prefix>signature"; an explicit value pins that exact name; an empty string disables the header. Only applies to "default" mode.
    """

    destinations_webhook_signature_header_template: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_WEBHOOK_SIGNATURE_HEADER_TEMPLATE"),
        pydantic.Field(alias="DESTINATIONS_WEBHOOK_SIGNATURE_HEADER_TEMPLATE"),
    ] = None
    destinations_webhook_signature_secret_encoding: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_WEBHOOK_SIGNATURE_SECRET_ENCODING"),
        pydantic.Field(
            alias="DESTINATIONS_WEBHOOK_SIGNATURE_SECRET_ENCODING",
            description='How the signature derives its HMAC key from the destination secret: "raw" uses the secret as-is, "base64" and "hex" decode it. Defaults to "raw". DESTINATIONS_WEBHOOK_SIGNING_SECRET_TEMPLATE must generate secrets this encoding can decode. Only applies to "default" mode.',
        ),
    ] = None
    """
    How the signature derives its HMAC key from the destination secret: "raw" uses the secret as-is, "base64" and "hex" decode it. Defaults to "raw". DESTINATIONS_WEBHOOK_SIGNING_SECRET_TEMPLATE must generate secrets this encoding can decode. Only applies to "default" mode.
    """

    destinations_webhook_signature_secret_prefix: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_WEBHOOK_SIGNATURE_SECRET_PREFIX"),
        pydantic.Field(
            alias="DESTINATIONS_WEBHOOK_SIGNATURE_SECRET_PREFIX",
            description='Prefix stripped from the destination secret before decoding (e.g., "whsec_"). Ignored when DESTINATIONS_WEBHOOK_SIGNATURE_SECRET_ENCODING is "raw". Only applies to "default" mode.',
        ),
    ] = None
    """
    Prefix stripped from the destination secret before decoding (e.g., "whsec_"). Ignored when DESTINATIONS_WEBHOOK_SIGNATURE_SECRET_ENCODING is "raw". Only applies to "default" mode.
    """

    destinations_webhook_signing_secret_template: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_WEBHOOK_SIGNING_SECRET_TEMPLATE"),
        pydantic.Field(alias="DESTINATIONS_WEBHOOK_SIGNING_SECRET_TEMPLATE"),
    ] = None
    destinations_webhook_timestamp_format: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_WEBHOOK_TIMESTAMP_FORMAT"),
        pydantic.Field(
            alias="DESTINATIONS_WEBHOOK_TIMESTAMP_FORMAT",
            description='Format of the timestamp header: "rfc3339" or "unix". Defaults to "rfc3339". Only applies to "default" mode.',
        ),
    ] = None
    """
    Format of the timestamp header: "rfc3339" or "unix". Defaults to "rfc3339". Only applies to "default" mode.
    """

    destinations_webhook_timestamp_header_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_WEBHOOK_TIMESTAMP_HEADER_NAME"),
        pydantic.Field(
            alias="DESTINATIONS_WEBHOOK_TIMESTAMP_HEADER_NAME",
            description='Complete name of the timestamp header. Unset uses the default "<prefix>timestamp"; an explicit value pins that exact name; an empty string disables the header. Only applies to "default" mode.',
        ),
    ] = None
    """
    Complete name of the timestamp header. Unset uses the default "<prefix>timestamp"; an explicit value pins that exact name; an empty string disables the header. Only applies to "default" mode.
    """

    destinations_webhook_topic_header_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DESTINATIONS_WEBHOOK_TOPIC_HEADER_NAME"),
        pydantic.Field(
            alias="DESTINATIONS_WEBHOOK_TOPIC_HEADER_NAME",
            description='Complete name of the topic header. Unset uses the default "<prefix>topic"; an explicit value pins that exact name; an empty string disables the header. Only applies to "default" mode.',
        ),
    ] = None
    """
    Complete name of the topic header. Unset uses the default "<prefix>topic"; an explicit value pins that exact name; an empty string disables the header. Only applies to "default" mode.
    """

    http_user_agent: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="HTTP_USER_AGENT"), pydantic.Field(alias="HTTP_USER_AGENT")
    ] = None
    idgen_attempt_prefix: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="IDGEN_ATTEMPT_PREFIX"), pydantic.Field(alias="IDGEN_ATTEMPT_PREFIX")
    ] = None
    idgen_destination_prefix: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="IDGEN_DESTINATION_PREFIX"),
        pydantic.Field(alias="IDGEN_DESTINATION_PREFIX"),
    ] = None
    idgen_event_prefix: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="IDGEN_EVENT_PREFIX"), pydantic.Field(alias="IDGEN_EVENT_PREFIX")
    ] = None
    idgen_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="IDGEN_TYPE"), pydantic.Field(alias="IDGEN_TYPE")
    ] = None
    max_destinations_per_tenant: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="MAX_DESTINATIONS_PER_TENANT"),
        pydantic.Field(alias="MAX_DESTINATIONS_PER_TENANT"),
    ] = None
    portal_brand_color: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="PORTAL_BRAND_COLOR"), pydantic.Field(alias="PORTAL_BRAND_COLOR")
    ] = None
    portal_disable_outpost_branding: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PORTAL_DISABLE_OUTPOST_BRANDING"),
        pydantic.Field(alias="PORTAL_DISABLE_OUTPOST_BRANDING"),
    ] = None
    portal_favicon_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="PORTAL_FAVICON_URL"), pydantic.Field(alias="PORTAL_FAVICON_URL")
    ] = None
    portal_force_theme: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="PORTAL_FORCE_THEME"), pydantic.Field(alias="PORTAL_FORCE_THEME")
    ] = None
    portal_logo: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="PORTAL_LOGO"), pydantic.Field(alias="PORTAL_LOGO")
    ] = None
    portal_logo_dark: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="PORTAL_LOGO_DARK"), pydantic.Field(alias="PORTAL_LOGO_DARK")
    ] = None
    portal_organization_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PORTAL_ORGANIZATION_NAME"),
        pydantic.Field(alias="PORTAL_ORGANIZATION_NAME"),
    ] = None
    portal_referer_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="PORTAL_REFERER_URL"), pydantic.Field(alias="PORTAL_REFERER_URL")
    ] = None
    portal_refresh_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="PORTAL_REFRESH_URL"), pydantic.Field(alias="PORTAL_REFRESH_URL")
    ] = None
    portal_enable_destination_filter: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PORTAL_ENABLE_DESTINATION_FILTER"),
        pydantic.Field(alias="PORTAL_ENABLE_DESTINATION_FILTER"),
    ] = None
    portal_enable_webhook_custom_headers: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PORTAL_ENABLE_WEBHOOK_CUSTOM_HEADERS"),
        pydantic.Field(alias="PORTAL_ENABLE_WEBHOOK_CUSTOM_HEADERS"),
    ] = None
    retry_interval_seconds: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="RETRY_INTERVAL_SECONDS"),
        pydantic.Field(alias="RETRY_INTERVAL_SECONDS"),
    ] = None
    max_retry_limit: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="MAX_RETRY_LIMIT"), pydantic.Field(alias="MAX_RETRY_LIMIT")
    ] = None
    retry_schedule: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="RETRY_SCHEDULE"), pydantic.Field(alias="RETRY_SCHEDULE")
    ] = None
    otel_exporter_otlp_endpoint: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="OTEL_EXPORTER_OTLP_ENDPOINT"),
        pydantic.Field(alias="OTEL_EXPORTER_OTLP_ENDPOINT"),
    ] = None
    otel_exporter_otlp_headers: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="OTEL_EXPORTER_OTLP_HEADERS"),
        pydantic.Field(alias="OTEL_EXPORTER_OTLP_HEADERS"),
    ] = None
    otel_exporter_otlp_protocol: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="OTEL_EXPORTER_OTLP_PROTOCOL"),
        pydantic.Field(alias="OTEL_EXPORTER_OTLP_PROTOCOL"),
    ] = None
    otel_exporter_otlp_traces_endpoint: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="OTEL_EXPORTER_OTLP_TRACES_ENDPOINT"),
        pydantic.Field(alias="OTEL_EXPORTER_OTLP_TRACES_ENDPOINT"),
    ] = None
    otel_exporter_otlp_metrics_endpoint: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="OTEL_EXPORTER_OTLP_METRICS_ENDPOINT"),
        pydantic.Field(alias="OTEL_EXPORTER_OTLP_METRICS_ENDPOINT"),
    ] = None
    otel_exporter_otlp_logs_endpoint: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="OTEL_EXPORTER_OTLP_LOGS_ENDPOINT"),
        pydantic.Field(alias="OTEL_EXPORTER_OTLP_LOGS_ENDPOINT"),
    ] = None
    otel_service_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="OTEL_SERVICE_NAME"), pydantic.Field(alias="OTEL_SERVICE_NAME")
    ] = None
    publish_aws_sqs_access_key_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PUBLISH_AWS_SQS_ACCESS_KEY_ID"),
        pydantic.Field(alias="PUBLISH_AWS_SQS_ACCESS_KEY_ID"),
    ] = None
    publish_aws_sqs_endpoint: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PUBLISH_AWS_SQS_ENDPOINT"),
        pydantic.Field(alias="PUBLISH_AWS_SQS_ENDPOINT"),
    ] = None
    publish_aws_sqs_queue: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PUBLISH_AWS_SQS_QUEUE"),
        pydantic.Field(alias="PUBLISH_AWS_SQS_QUEUE"),
    ] = None
    publish_aws_sqs_region: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PUBLISH_AWS_SQS_REGION"),
        pydantic.Field(alias="PUBLISH_AWS_SQS_REGION"),
    ] = None
    publish_aws_sqs_secret_access_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PUBLISH_AWS_SQS_SECRET_ACCESS_KEY"),
        pydantic.Field(alias="PUBLISH_AWS_SQS_SECRET_ACCESS_KEY"),
    ] = None
    publish_azure_servicebus_connection_string: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PUBLISH_AZURE_SERVICEBUS_CONNECTION_STRING"),
        pydantic.Field(alias="PUBLISH_AZURE_SERVICEBUS_CONNECTION_STRING"),
    ] = None
    publish_azure_servicebus_subscription: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PUBLISH_AZURE_SERVICEBUS_SUBSCRIPTION"),
        pydantic.Field(alias="PUBLISH_AZURE_SERVICEBUS_SUBSCRIPTION"),
    ] = None
    publish_azure_servicebus_topic: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PUBLISH_AZURE_SERVICEBUS_TOPIC"),
        pydantic.Field(alias="PUBLISH_AZURE_SERVICEBUS_TOPIC"),
    ] = None
    publish_gcp_pubsub_project: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PUBLISH_GCP_PUBSUB_PROJECT"),
        pydantic.Field(alias="PUBLISH_GCP_PUBSUB_PROJECT"),
    ] = None
    publish_gcp_pubsub_service_account_credentials: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PUBLISH_GCP_PUBSUB_SERVICE_ACCOUNT_CREDENTIALS"),
        pydantic.Field(alias="PUBLISH_GCP_PUBSUB_SERVICE_ACCOUNT_CREDENTIALS"),
    ] = None
    publish_gcp_pubsub_subscription: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PUBLISH_GCP_PUBSUB_SUBSCRIPTION"),
        pydantic.Field(alias="PUBLISH_GCP_PUBSUB_SUBSCRIPTION"),
    ] = None
    publish_gcp_pubsub_topic: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PUBLISH_GCP_PUBSUB_TOPIC"),
        pydantic.Field(alias="PUBLISH_GCP_PUBSUB_TOPIC"),
    ] = None
    publish_rabbitmq_exchange: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PUBLISH_RABBITMQ_EXCHANGE"),
        pydantic.Field(alias="PUBLISH_RABBITMQ_EXCHANGE"),
    ] = None
    publish_rabbitmq_queue: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PUBLISH_RABBITMQ_QUEUE"),
        pydantic.Field(alias="PUBLISH_RABBITMQ_QUEUE"),
    ] = None
    publish_rabbitmq_server_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PUBLISH_RABBITMQ_SERVER_URL"),
        pydantic.Field(alias="PUBLISH_RABBITMQ_SERVER_URL"),
    ] = None
    topics: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="TOPICS"), pydantic.Field(alias="TOPICS")
    ] = None
    topics_allow_wildcards: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="TOPICS_ALLOW_WILDCARDS"),
        pydantic.Field(alias="TOPICS_ALLOW_WILDCARDS"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
