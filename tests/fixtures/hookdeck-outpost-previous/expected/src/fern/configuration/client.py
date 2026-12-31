

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.managed_config import ManagedConfig
from .raw_client import AsyncRawConfigurationClient, RawConfigurationClient


OMIT = typing.cast(typing.Any, ...)


class ConfigurationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawConfigurationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawConfigurationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawConfigurationClient
        """
        return self._raw_client

    def get_managed_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> ManagedConfig:
        """
        Returns managed Outpost configuration values.

        This endpoint is only available for the managed version.
        In self-hosted deployments, configuration is controlled through environment variables instead.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedConfig
            Managed configuration.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.configuration.get_managed_config()
        """
        _response = self._raw_client.get_managed_config(request_options=request_options)
        return _response.data

    def update_managed_config(
        self,
        *,
        alert_auto_disable_destination: typing.Optional[str] = OMIT,
        alert_consecutive_failure_count: typing.Optional[str] = OMIT,
        alert_exhausted_retries_window_seconds: typing.Optional[str] = OMIT,
        delivery_timeout_seconds: typing.Optional[str] = OMIT,
        destinations_aws_kinesis_metadata_in_payload: typing.Optional[str] = OMIT,
        destinations_include_millisecond_timestamp: typing.Optional[str] = OMIT,
        destinations_webhook_compat_headers: typing.Optional[str] = OMIT,
        destinations_webhook_compat_signature_algorithm: typing.Optional[str] = OMIT,
        destinations_webhook_compat_signature_content_template: typing.Optional[str] = OMIT,
        destinations_webhook_compat_signature_encoding: typing.Optional[str] = OMIT,
        destinations_webhook_compat_signature_header_name: typing.Optional[str] = OMIT,
        destinations_webhook_compat_signature_header_template: typing.Optional[str] = OMIT,
        destinations_webhook_compat_signature_secret_encoding: typing.Optional[str] = OMIT,
        destinations_webhook_compat_signature_secret_prefix: typing.Optional[str] = OMIT,
        destinations_webhook_event_id_header_name: typing.Optional[str] = OMIT,
        destinations_webhook_header_prefix: typing.Optional[str] = OMIT,
        destinations_webhook_mode: typing.Optional[str] = OMIT,
        destinations_webhook_proxy_url: typing.Optional[str] = OMIT,
        destinations_webhook_signature_algorithm: typing.Optional[str] = OMIT,
        destinations_webhook_signature_content_template: typing.Optional[str] = OMIT,
        destinations_webhook_signature_encoding: typing.Optional[str] = OMIT,
        destinations_webhook_signature_header_name: typing.Optional[str] = OMIT,
        destinations_webhook_signature_header_template: typing.Optional[str] = OMIT,
        destinations_webhook_signature_secret_encoding: typing.Optional[str] = OMIT,
        destinations_webhook_signature_secret_prefix: typing.Optional[str] = OMIT,
        destinations_webhook_signing_secret_template: typing.Optional[str] = OMIT,
        destinations_webhook_timestamp_format: typing.Optional[str] = OMIT,
        destinations_webhook_timestamp_header_name: typing.Optional[str] = OMIT,
        destinations_webhook_topic_header_name: typing.Optional[str] = OMIT,
        http_user_agent: typing.Optional[str] = OMIT,
        idgen_attempt_prefix: typing.Optional[str] = OMIT,
        idgen_destination_prefix: typing.Optional[str] = OMIT,
        idgen_event_prefix: typing.Optional[str] = OMIT,
        idgen_type: typing.Optional[str] = OMIT,
        max_destinations_per_tenant: typing.Optional[str] = OMIT,
        portal_brand_color: typing.Optional[str] = OMIT,
        portal_disable_outpost_branding: typing.Optional[str] = OMIT,
        portal_favicon_url: typing.Optional[str] = OMIT,
        portal_force_theme: typing.Optional[str] = OMIT,
        portal_logo: typing.Optional[str] = OMIT,
        portal_logo_dark: typing.Optional[str] = OMIT,
        portal_organization_name: typing.Optional[str] = OMIT,
        portal_referer_url: typing.Optional[str] = OMIT,
        portal_refresh_url: typing.Optional[str] = OMIT,
        portal_enable_destination_filter: typing.Optional[str] = OMIT,
        portal_enable_webhook_custom_headers: typing.Optional[str] = OMIT,
        retry_interval_seconds: typing.Optional[str] = OMIT,
        max_retry_limit: typing.Optional[str] = OMIT,
        retry_schedule: typing.Optional[str] = OMIT,
        otel_exporter_otlp_endpoint: typing.Optional[str] = OMIT,
        otel_exporter_otlp_headers: typing.Optional[str] = OMIT,
        otel_exporter_otlp_protocol: typing.Optional[str] = OMIT,
        otel_exporter_otlp_traces_endpoint: typing.Optional[str] = OMIT,
        otel_exporter_otlp_metrics_endpoint: typing.Optional[str] = OMIT,
        otel_exporter_otlp_logs_endpoint: typing.Optional[str] = OMIT,
        otel_service_name: typing.Optional[str] = OMIT,
        publish_aws_sqs_access_key_id: typing.Optional[str] = OMIT,
        publish_aws_sqs_endpoint: typing.Optional[str] = OMIT,
        publish_aws_sqs_queue: typing.Optional[str] = OMIT,
        publish_aws_sqs_region: typing.Optional[str] = OMIT,
        publish_aws_sqs_secret_access_key: typing.Optional[str] = OMIT,
        publish_azure_servicebus_connection_string: typing.Optional[str] = OMIT,
        publish_azure_servicebus_subscription: typing.Optional[str] = OMIT,
        publish_azure_servicebus_topic: typing.Optional[str] = OMIT,
        publish_gcp_pubsub_project: typing.Optional[str] = OMIT,
        publish_gcp_pubsub_service_account_credentials: typing.Optional[str] = OMIT,
        publish_gcp_pubsub_subscription: typing.Optional[str] = OMIT,
        publish_gcp_pubsub_topic: typing.Optional[str] = OMIT,
        publish_rabbitmq_exchange: typing.Optional[str] = OMIT,
        publish_rabbitmq_queue: typing.Optional[str] = OMIT,
        publish_rabbitmq_server_url: typing.Optional[str] = OMIT,
        topics: typing.Optional[str] = OMIT,
        topics_allow_wildcards: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ManagedConfig:
        """
        Updates one or more managed Outpost configuration values. Null values clear the configuration and reverts to Outpost default behavior.

        This endpoint is only available for the managed version.
        In self-hosted deployments, configuration is controlled through environment variables instead.

        Only the supported configuration keys are accepted.

        Parameters
        ----------
        alert_auto_disable_destination : typing.Optional[str]
            If "true", automatically disables a destination once ALERT_CONSECUTIVE_FAILURE_COUNT is reached. Has no effect when consecutive-failure alerting is disabled.

        alert_consecutive_failure_count : typing.Optional[str]
            Consecutive delivery failures before alerting on a destination (and disabling it when ALERT_AUTO_DISABLE_DESTINATION is "true"). Omit for the default of 100; set to an empty string to disable consecutive-failure alerting entirely.

        alert_exhausted_retries_window_seconds : typing.Optional[str]
            Suppression window in seconds for exhausted_retries alerts: the first exhaustion per destination alerts and subsequent ones within the window are suppressed ("0" = no suppression). Omit for the default of 3600; set to an empty string to disable exhausted_retries alerting entirely.

        delivery_timeout_seconds : typing.Optional[str]

        destinations_aws_kinesis_metadata_in_payload : typing.Optional[str]

        destinations_include_millisecond_timestamp : typing.Optional[str]

        destinations_webhook_compat_headers : typing.Optional[str]
            Additional headers sent with the compat signature, as comma-separated "name=template" pairs. Available variables: {{.EventID}}, {{.Topic}}, {{.Timestamp}}. Use "\\," for a literal comma in a template.

        destinations_webhook_compat_signature_algorithm : typing.Optional[str]
            Algorithm for the compat signature. Defaults to "hmac-sha256".

        destinations_webhook_compat_signature_content_template : typing.Optional[str]
            Go template for the content signed by the compat signature. Same variables as DESTINATIONS_WEBHOOK_SIGNATURE_CONTENT_TEMPLATE. Defaults to "{{.Body}}".

        destinations_webhook_compat_signature_encoding : typing.Optional[str]
            Encoding for the compat signature ("hex" or "base64"). Defaults to "hex".

        destinations_webhook_compat_signature_header_name : typing.Optional[str]
            Complete name of the compat signature header. Setting it sends a second signature, in a previous scheme, alongside the primary one.

        destinations_webhook_compat_signature_header_template : typing.Optional[str]
            Go template for the value of the compat signature header. Same variables as DESTINATIONS_WEBHOOK_SIGNATURE_HEADER_TEMPLATE. Defaults to "v0={{.Signatures | join ","}}".

        destinations_webhook_compat_signature_secret_encoding : typing.Optional[str]
            How the compat signature derives its HMAC key from the destination secret: "raw", "base64" or "hex". Defaults to "raw". A destination whose secret can't be decoded doesn't receive the compat signature.

        destinations_webhook_compat_signature_secret_prefix : typing.Optional[str]
            Prefix stripped from the destination secret before decoding for the compat signature (e.g., "whsec_").

        destinations_webhook_event_id_header_name : typing.Optional[str]
            Complete name of the event ID header. Unset uses the default "<prefix>event-id"; an explicit value pins that exact name; an empty string disables the header. Only applies to "default" mode.

        destinations_webhook_header_prefix : typing.Optional[str]

        destinations_webhook_mode : typing.Optional[str]

        destinations_webhook_proxy_url : typing.Optional[str]

        destinations_webhook_signature_algorithm : typing.Optional[str]

        destinations_webhook_signature_content_template : typing.Optional[str]

        destinations_webhook_signature_encoding : typing.Optional[str]

        destinations_webhook_signature_header_name : typing.Optional[str]
            Complete name of the signature header. Unset uses the default "<prefix>signature"; an explicit value pins that exact name; an empty string disables the header. Only applies to "default" mode.

        destinations_webhook_signature_header_template : typing.Optional[str]

        destinations_webhook_signature_secret_encoding : typing.Optional[str]
            How the signature derives its HMAC key from the destination secret: "raw" uses the secret as-is, "base64" and "hex" decode it. Defaults to "raw". DESTINATIONS_WEBHOOK_SIGNING_SECRET_TEMPLATE must generate secrets this encoding can decode. Only applies to "default" mode.

        destinations_webhook_signature_secret_prefix : typing.Optional[str]
            Prefix stripped from the destination secret before decoding (e.g., "whsec_"). Ignored when DESTINATIONS_WEBHOOK_SIGNATURE_SECRET_ENCODING is "raw". Only applies to "default" mode.

        destinations_webhook_signing_secret_template : typing.Optional[str]

        destinations_webhook_timestamp_format : typing.Optional[str]
            Format of the timestamp header: "rfc3339" or "unix". Defaults to "rfc3339". Only applies to "default" mode.

        destinations_webhook_timestamp_header_name : typing.Optional[str]
            Complete name of the timestamp header. Unset uses the default "<prefix>timestamp"; an explicit value pins that exact name; an empty string disables the header. Only applies to "default" mode.

        destinations_webhook_topic_header_name : typing.Optional[str]
            Complete name of the topic header. Unset uses the default "<prefix>topic"; an explicit value pins that exact name; an empty string disables the header. Only applies to "default" mode.

        http_user_agent : typing.Optional[str]

        idgen_attempt_prefix : typing.Optional[str]

        idgen_destination_prefix : typing.Optional[str]

        idgen_event_prefix : typing.Optional[str]

        idgen_type : typing.Optional[str]

        max_destinations_per_tenant : typing.Optional[str]

        portal_brand_color : typing.Optional[str]

        portal_disable_outpost_branding : typing.Optional[str]

        portal_favicon_url : typing.Optional[str]

        portal_force_theme : typing.Optional[str]

        portal_logo : typing.Optional[str]

        portal_logo_dark : typing.Optional[str]

        portal_organization_name : typing.Optional[str]

        portal_referer_url : typing.Optional[str]

        portal_refresh_url : typing.Optional[str]

        portal_enable_destination_filter : typing.Optional[str]

        portal_enable_webhook_custom_headers : typing.Optional[str]

        retry_interval_seconds : typing.Optional[str]

        max_retry_limit : typing.Optional[str]

        retry_schedule : typing.Optional[str]

        otel_exporter_otlp_endpoint : typing.Optional[str]

        otel_exporter_otlp_headers : typing.Optional[str]

        otel_exporter_otlp_protocol : typing.Optional[str]

        otel_exporter_otlp_traces_endpoint : typing.Optional[str]

        otel_exporter_otlp_metrics_endpoint : typing.Optional[str]

        otel_exporter_otlp_logs_endpoint : typing.Optional[str]

        otel_service_name : typing.Optional[str]

        publish_aws_sqs_access_key_id : typing.Optional[str]

        publish_aws_sqs_endpoint : typing.Optional[str]

        publish_aws_sqs_queue : typing.Optional[str]

        publish_aws_sqs_region : typing.Optional[str]

        publish_aws_sqs_secret_access_key : typing.Optional[str]

        publish_azure_servicebus_connection_string : typing.Optional[str]

        publish_azure_servicebus_subscription : typing.Optional[str]

        publish_azure_servicebus_topic : typing.Optional[str]

        publish_gcp_pubsub_project : typing.Optional[str]

        publish_gcp_pubsub_service_account_credentials : typing.Optional[str]

        publish_gcp_pubsub_subscription : typing.Optional[str]

        publish_gcp_pubsub_topic : typing.Optional[str]

        publish_rabbitmq_exchange : typing.Optional[str]

        publish_rabbitmq_queue : typing.Optional[str]

        publish_rabbitmq_server_url : typing.Optional[str]

        topics : typing.Optional[str]

        topics_allow_wildcards : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedConfig
            Updated managed configuration.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.configuration.update_managed_config(
            destinations_webhook_mode="default",
            topics="user.created,user.updated",
            topics_allow_wildcards="false",
        )
        """
        _response = self._raw_client.update_managed_config(
            alert_auto_disable_destination=alert_auto_disable_destination,
            alert_consecutive_failure_count=alert_consecutive_failure_count,
            alert_exhausted_retries_window_seconds=alert_exhausted_retries_window_seconds,
            delivery_timeout_seconds=delivery_timeout_seconds,
            destinations_aws_kinesis_metadata_in_payload=destinations_aws_kinesis_metadata_in_payload,
            destinations_include_millisecond_timestamp=destinations_include_millisecond_timestamp,
            destinations_webhook_compat_headers=destinations_webhook_compat_headers,
            destinations_webhook_compat_signature_algorithm=destinations_webhook_compat_signature_algorithm,
            destinations_webhook_compat_signature_content_template=destinations_webhook_compat_signature_content_template,
            destinations_webhook_compat_signature_encoding=destinations_webhook_compat_signature_encoding,
            destinations_webhook_compat_signature_header_name=destinations_webhook_compat_signature_header_name,
            destinations_webhook_compat_signature_header_template=destinations_webhook_compat_signature_header_template,
            destinations_webhook_compat_signature_secret_encoding=destinations_webhook_compat_signature_secret_encoding,
            destinations_webhook_compat_signature_secret_prefix=destinations_webhook_compat_signature_secret_prefix,
            destinations_webhook_event_id_header_name=destinations_webhook_event_id_header_name,
            destinations_webhook_header_prefix=destinations_webhook_header_prefix,
            destinations_webhook_mode=destinations_webhook_mode,
            destinations_webhook_proxy_url=destinations_webhook_proxy_url,
            destinations_webhook_signature_algorithm=destinations_webhook_signature_algorithm,
            destinations_webhook_signature_content_template=destinations_webhook_signature_content_template,
            destinations_webhook_signature_encoding=destinations_webhook_signature_encoding,
            destinations_webhook_signature_header_name=destinations_webhook_signature_header_name,
            destinations_webhook_signature_header_template=destinations_webhook_signature_header_template,
            destinations_webhook_signature_secret_encoding=destinations_webhook_signature_secret_encoding,
            destinations_webhook_signature_secret_prefix=destinations_webhook_signature_secret_prefix,
            destinations_webhook_signing_secret_template=destinations_webhook_signing_secret_template,
            destinations_webhook_timestamp_format=destinations_webhook_timestamp_format,
            destinations_webhook_timestamp_header_name=destinations_webhook_timestamp_header_name,
            destinations_webhook_topic_header_name=destinations_webhook_topic_header_name,
            http_user_agent=http_user_agent,
            idgen_attempt_prefix=idgen_attempt_prefix,
            idgen_destination_prefix=idgen_destination_prefix,
            idgen_event_prefix=idgen_event_prefix,
            idgen_type=idgen_type,
            max_destinations_per_tenant=max_destinations_per_tenant,
            portal_brand_color=portal_brand_color,
            portal_disable_outpost_branding=portal_disable_outpost_branding,
            portal_favicon_url=portal_favicon_url,
            portal_force_theme=portal_force_theme,
            portal_logo=portal_logo,
            portal_logo_dark=portal_logo_dark,
            portal_organization_name=portal_organization_name,
            portal_referer_url=portal_referer_url,
            portal_refresh_url=portal_refresh_url,
            portal_enable_destination_filter=portal_enable_destination_filter,
            portal_enable_webhook_custom_headers=portal_enable_webhook_custom_headers,
            retry_interval_seconds=retry_interval_seconds,
            max_retry_limit=max_retry_limit,
            retry_schedule=retry_schedule,
            otel_exporter_otlp_endpoint=otel_exporter_otlp_endpoint,
            otel_exporter_otlp_headers=otel_exporter_otlp_headers,
            otel_exporter_otlp_protocol=otel_exporter_otlp_protocol,
            otel_exporter_otlp_traces_endpoint=otel_exporter_otlp_traces_endpoint,
            otel_exporter_otlp_metrics_endpoint=otel_exporter_otlp_metrics_endpoint,
            otel_exporter_otlp_logs_endpoint=otel_exporter_otlp_logs_endpoint,
            otel_service_name=otel_service_name,
            publish_aws_sqs_access_key_id=publish_aws_sqs_access_key_id,
            publish_aws_sqs_endpoint=publish_aws_sqs_endpoint,
            publish_aws_sqs_queue=publish_aws_sqs_queue,
            publish_aws_sqs_region=publish_aws_sqs_region,
            publish_aws_sqs_secret_access_key=publish_aws_sqs_secret_access_key,
            publish_azure_servicebus_connection_string=publish_azure_servicebus_connection_string,
            publish_azure_servicebus_subscription=publish_azure_servicebus_subscription,
            publish_azure_servicebus_topic=publish_azure_servicebus_topic,
            publish_gcp_pubsub_project=publish_gcp_pubsub_project,
            publish_gcp_pubsub_service_account_credentials=publish_gcp_pubsub_service_account_credentials,
            publish_gcp_pubsub_subscription=publish_gcp_pubsub_subscription,
            publish_gcp_pubsub_topic=publish_gcp_pubsub_topic,
            publish_rabbitmq_exchange=publish_rabbitmq_exchange,
            publish_rabbitmq_queue=publish_rabbitmq_queue,
            publish_rabbitmq_server_url=publish_rabbitmq_server_url,
            topics=topics,
            topics_allow_wildcards=topics_allow_wildcards,
            request_options=request_options,
        )
        return _response.data


class AsyncConfigurationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawConfigurationClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawConfigurationClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawConfigurationClient
        """
        return self._raw_client

    async def get_managed_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> ManagedConfig:
        """
        Returns managed Outpost configuration values.

        This endpoint is only available for the managed version.
        In self-hosted deployments, configuration is controlled through environment variables instead.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedConfig
            Managed configuration.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.configuration.get_managed_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_managed_config(request_options=request_options)
        return _response.data

    async def update_managed_config(
        self,
        *,
        alert_auto_disable_destination: typing.Optional[str] = OMIT,
        alert_consecutive_failure_count: typing.Optional[str] = OMIT,
        alert_exhausted_retries_window_seconds: typing.Optional[str] = OMIT,
        delivery_timeout_seconds: typing.Optional[str] = OMIT,
        destinations_aws_kinesis_metadata_in_payload: typing.Optional[str] = OMIT,
        destinations_include_millisecond_timestamp: typing.Optional[str] = OMIT,
        destinations_webhook_compat_headers: typing.Optional[str] = OMIT,
        destinations_webhook_compat_signature_algorithm: typing.Optional[str] = OMIT,
        destinations_webhook_compat_signature_content_template: typing.Optional[str] = OMIT,
        destinations_webhook_compat_signature_encoding: typing.Optional[str] = OMIT,
        destinations_webhook_compat_signature_header_name: typing.Optional[str] = OMIT,
        destinations_webhook_compat_signature_header_template: typing.Optional[str] = OMIT,
        destinations_webhook_compat_signature_secret_encoding: typing.Optional[str] = OMIT,
        destinations_webhook_compat_signature_secret_prefix: typing.Optional[str] = OMIT,
        destinations_webhook_event_id_header_name: typing.Optional[str] = OMIT,
        destinations_webhook_header_prefix: typing.Optional[str] = OMIT,
        destinations_webhook_mode: typing.Optional[str] = OMIT,
        destinations_webhook_proxy_url: typing.Optional[str] = OMIT,
        destinations_webhook_signature_algorithm: typing.Optional[str] = OMIT,
        destinations_webhook_signature_content_template: typing.Optional[str] = OMIT,
        destinations_webhook_signature_encoding: typing.Optional[str] = OMIT,
        destinations_webhook_signature_header_name: typing.Optional[str] = OMIT,
        destinations_webhook_signature_header_template: typing.Optional[str] = OMIT,
        destinations_webhook_signature_secret_encoding: typing.Optional[str] = OMIT,
        destinations_webhook_signature_secret_prefix: typing.Optional[str] = OMIT,
        destinations_webhook_signing_secret_template: typing.Optional[str] = OMIT,
        destinations_webhook_timestamp_format: typing.Optional[str] = OMIT,
        destinations_webhook_timestamp_header_name: typing.Optional[str] = OMIT,
        destinations_webhook_topic_header_name: typing.Optional[str] = OMIT,
        http_user_agent: typing.Optional[str] = OMIT,
        idgen_attempt_prefix: typing.Optional[str] = OMIT,
        idgen_destination_prefix: typing.Optional[str] = OMIT,
        idgen_event_prefix: typing.Optional[str] = OMIT,
        idgen_type: typing.Optional[str] = OMIT,
        max_destinations_per_tenant: typing.Optional[str] = OMIT,
        portal_brand_color: typing.Optional[str] = OMIT,
        portal_disable_outpost_branding: typing.Optional[str] = OMIT,
        portal_favicon_url: typing.Optional[str] = OMIT,
        portal_force_theme: typing.Optional[str] = OMIT,
        portal_logo: typing.Optional[str] = OMIT,
        portal_logo_dark: typing.Optional[str] = OMIT,
        portal_organization_name: typing.Optional[str] = OMIT,
        portal_referer_url: typing.Optional[str] = OMIT,
        portal_refresh_url: typing.Optional[str] = OMIT,
        portal_enable_destination_filter: typing.Optional[str] = OMIT,
        portal_enable_webhook_custom_headers: typing.Optional[str] = OMIT,
        retry_interval_seconds: typing.Optional[str] = OMIT,
        max_retry_limit: typing.Optional[str] = OMIT,
        retry_schedule: typing.Optional[str] = OMIT,
        otel_exporter_otlp_endpoint: typing.Optional[str] = OMIT,
        otel_exporter_otlp_headers: typing.Optional[str] = OMIT,
        otel_exporter_otlp_protocol: typing.Optional[str] = OMIT,
        otel_exporter_otlp_traces_endpoint: typing.Optional[str] = OMIT,
        otel_exporter_otlp_metrics_endpoint: typing.Optional[str] = OMIT,
        otel_exporter_otlp_logs_endpoint: typing.Optional[str] = OMIT,
        otel_service_name: typing.Optional[str] = OMIT,
        publish_aws_sqs_access_key_id: typing.Optional[str] = OMIT,
        publish_aws_sqs_endpoint: typing.Optional[str] = OMIT,
        publish_aws_sqs_queue: typing.Optional[str] = OMIT,
        publish_aws_sqs_region: typing.Optional[str] = OMIT,
        publish_aws_sqs_secret_access_key: typing.Optional[str] = OMIT,
        publish_azure_servicebus_connection_string: typing.Optional[str] = OMIT,
        publish_azure_servicebus_subscription: typing.Optional[str] = OMIT,
        publish_azure_servicebus_topic: typing.Optional[str] = OMIT,
        publish_gcp_pubsub_project: typing.Optional[str] = OMIT,
        publish_gcp_pubsub_service_account_credentials: typing.Optional[str] = OMIT,
        publish_gcp_pubsub_subscription: typing.Optional[str] = OMIT,
        publish_gcp_pubsub_topic: typing.Optional[str] = OMIT,
        publish_rabbitmq_exchange: typing.Optional[str] = OMIT,
        publish_rabbitmq_queue: typing.Optional[str] = OMIT,
        publish_rabbitmq_server_url: typing.Optional[str] = OMIT,
        topics: typing.Optional[str] = OMIT,
        topics_allow_wildcards: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ManagedConfig:
        """
        Updates one or more managed Outpost configuration values. Null values clear the configuration and reverts to Outpost default behavior.

        This endpoint is only available for the managed version.
        In self-hosted deployments, configuration is controlled through environment variables instead.

        Only the supported configuration keys are accepted.

        Parameters
        ----------
        alert_auto_disable_destination : typing.Optional[str]
            If "true", automatically disables a destination once ALERT_CONSECUTIVE_FAILURE_COUNT is reached. Has no effect when consecutive-failure alerting is disabled.

        alert_consecutive_failure_count : typing.Optional[str]
            Consecutive delivery failures before alerting on a destination (and disabling it when ALERT_AUTO_DISABLE_DESTINATION is "true"). Omit for the default of 100; set to an empty string to disable consecutive-failure alerting entirely.

        alert_exhausted_retries_window_seconds : typing.Optional[str]
            Suppression window in seconds for exhausted_retries alerts: the first exhaustion per destination alerts and subsequent ones within the window are suppressed ("0" = no suppression). Omit for the default of 3600; set to an empty string to disable exhausted_retries alerting entirely.

        delivery_timeout_seconds : typing.Optional[str]

        destinations_aws_kinesis_metadata_in_payload : typing.Optional[str]

        destinations_include_millisecond_timestamp : typing.Optional[str]

        destinations_webhook_compat_headers : typing.Optional[str]
            Additional headers sent with the compat signature, as comma-separated "name=template" pairs. Available variables: {{.EventID}}, {{.Topic}}, {{.Timestamp}}. Use "\\," for a literal comma in a template.

        destinations_webhook_compat_signature_algorithm : typing.Optional[str]
            Algorithm for the compat signature. Defaults to "hmac-sha256".

        destinations_webhook_compat_signature_content_template : typing.Optional[str]
            Go template for the content signed by the compat signature. Same variables as DESTINATIONS_WEBHOOK_SIGNATURE_CONTENT_TEMPLATE. Defaults to "{{.Body}}".

        destinations_webhook_compat_signature_encoding : typing.Optional[str]
            Encoding for the compat signature ("hex" or "base64"). Defaults to "hex".

        destinations_webhook_compat_signature_header_name : typing.Optional[str]
            Complete name of the compat signature header. Setting it sends a second signature, in a previous scheme, alongside the primary one.

        destinations_webhook_compat_signature_header_template : typing.Optional[str]
            Go template for the value of the compat signature header. Same variables as DESTINATIONS_WEBHOOK_SIGNATURE_HEADER_TEMPLATE. Defaults to "v0={{.Signatures | join ","}}".

        destinations_webhook_compat_signature_secret_encoding : typing.Optional[str]
            How the compat signature derives its HMAC key from the destination secret: "raw", "base64" or "hex". Defaults to "raw". A destination whose secret can't be decoded doesn't receive the compat signature.

        destinations_webhook_compat_signature_secret_prefix : typing.Optional[str]
            Prefix stripped from the destination secret before decoding for the compat signature (e.g., "whsec_").

        destinations_webhook_event_id_header_name : typing.Optional[str]
            Complete name of the event ID header. Unset uses the default "<prefix>event-id"; an explicit value pins that exact name; an empty string disables the header. Only applies to "default" mode.

        destinations_webhook_header_prefix : typing.Optional[str]

        destinations_webhook_mode : typing.Optional[str]

        destinations_webhook_proxy_url : typing.Optional[str]

        destinations_webhook_signature_algorithm : typing.Optional[str]

        destinations_webhook_signature_content_template : typing.Optional[str]

        destinations_webhook_signature_encoding : typing.Optional[str]

        destinations_webhook_signature_header_name : typing.Optional[str]
            Complete name of the signature header. Unset uses the default "<prefix>signature"; an explicit value pins that exact name; an empty string disables the header. Only applies to "default" mode.

        destinations_webhook_signature_header_template : typing.Optional[str]

        destinations_webhook_signature_secret_encoding : typing.Optional[str]
            How the signature derives its HMAC key from the destination secret: "raw" uses the secret as-is, "base64" and "hex" decode it. Defaults to "raw". DESTINATIONS_WEBHOOK_SIGNING_SECRET_TEMPLATE must generate secrets this encoding can decode. Only applies to "default" mode.

        destinations_webhook_signature_secret_prefix : typing.Optional[str]
            Prefix stripped from the destination secret before decoding (e.g., "whsec_"). Ignored when DESTINATIONS_WEBHOOK_SIGNATURE_SECRET_ENCODING is "raw". Only applies to "default" mode.

        destinations_webhook_signing_secret_template : typing.Optional[str]

        destinations_webhook_timestamp_format : typing.Optional[str]
            Format of the timestamp header: "rfc3339" or "unix". Defaults to "rfc3339". Only applies to "default" mode.

        destinations_webhook_timestamp_header_name : typing.Optional[str]
            Complete name of the timestamp header. Unset uses the default "<prefix>timestamp"; an explicit value pins that exact name; an empty string disables the header. Only applies to "default" mode.

        destinations_webhook_topic_header_name : typing.Optional[str]
            Complete name of the topic header. Unset uses the default "<prefix>topic"; an explicit value pins that exact name; an empty string disables the header. Only applies to "default" mode.

        http_user_agent : typing.Optional[str]

        idgen_attempt_prefix : typing.Optional[str]

        idgen_destination_prefix : typing.Optional[str]

        idgen_event_prefix : typing.Optional[str]

        idgen_type : typing.Optional[str]

        max_destinations_per_tenant : typing.Optional[str]

        portal_brand_color : typing.Optional[str]

        portal_disable_outpost_branding : typing.Optional[str]

        portal_favicon_url : typing.Optional[str]

        portal_force_theme : typing.Optional[str]

        portal_logo : typing.Optional[str]

        portal_logo_dark : typing.Optional[str]

        portal_organization_name : typing.Optional[str]

        portal_referer_url : typing.Optional[str]

        portal_refresh_url : typing.Optional[str]

        portal_enable_destination_filter : typing.Optional[str]

        portal_enable_webhook_custom_headers : typing.Optional[str]

        retry_interval_seconds : typing.Optional[str]

        max_retry_limit : typing.Optional[str]

        retry_schedule : typing.Optional[str]

        otel_exporter_otlp_endpoint : typing.Optional[str]

        otel_exporter_otlp_headers : typing.Optional[str]

        otel_exporter_otlp_protocol : typing.Optional[str]

        otel_exporter_otlp_traces_endpoint : typing.Optional[str]

        otel_exporter_otlp_metrics_endpoint : typing.Optional[str]

        otel_exporter_otlp_logs_endpoint : typing.Optional[str]

        otel_service_name : typing.Optional[str]

        publish_aws_sqs_access_key_id : typing.Optional[str]

        publish_aws_sqs_endpoint : typing.Optional[str]

        publish_aws_sqs_queue : typing.Optional[str]

        publish_aws_sqs_region : typing.Optional[str]

        publish_aws_sqs_secret_access_key : typing.Optional[str]

        publish_azure_servicebus_connection_string : typing.Optional[str]

        publish_azure_servicebus_subscription : typing.Optional[str]

        publish_azure_servicebus_topic : typing.Optional[str]

        publish_gcp_pubsub_project : typing.Optional[str]

        publish_gcp_pubsub_service_account_credentials : typing.Optional[str]

        publish_gcp_pubsub_subscription : typing.Optional[str]

        publish_gcp_pubsub_topic : typing.Optional[str]

        publish_rabbitmq_exchange : typing.Optional[str]

        publish_rabbitmq_queue : typing.Optional[str]

        publish_rabbitmq_server_url : typing.Optional[str]

        topics : typing.Optional[str]

        topics_allow_wildcards : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ManagedConfig
            Updated managed configuration.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.configuration.update_managed_config(
                destinations_webhook_mode="default",
                topics="user.created,user.updated",
                topics_allow_wildcards="false",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_managed_config(
            alert_auto_disable_destination=alert_auto_disable_destination,
            alert_consecutive_failure_count=alert_consecutive_failure_count,
            alert_exhausted_retries_window_seconds=alert_exhausted_retries_window_seconds,
            delivery_timeout_seconds=delivery_timeout_seconds,
            destinations_aws_kinesis_metadata_in_payload=destinations_aws_kinesis_metadata_in_payload,
            destinations_include_millisecond_timestamp=destinations_include_millisecond_timestamp,
            destinations_webhook_compat_headers=destinations_webhook_compat_headers,
            destinations_webhook_compat_signature_algorithm=destinations_webhook_compat_signature_algorithm,
            destinations_webhook_compat_signature_content_template=destinations_webhook_compat_signature_content_template,
            destinations_webhook_compat_signature_encoding=destinations_webhook_compat_signature_encoding,
            destinations_webhook_compat_signature_header_name=destinations_webhook_compat_signature_header_name,
            destinations_webhook_compat_signature_header_template=destinations_webhook_compat_signature_header_template,
            destinations_webhook_compat_signature_secret_encoding=destinations_webhook_compat_signature_secret_encoding,
            destinations_webhook_compat_signature_secret_prefix=destinations_webhook_compat_signature_secret_prefix,
            destinations_webhook_event_id_header_name=destinations_webhook_event_id_header_name,
            destinations_webhook_header_prefix=destinations_webhook_header_prefix,
            destinations_webhook_mode=destinations_webhook_mode,
            destinations_webhook_proxy_url=destinations_webhook_proxy_url,
            destinations_webhook_signature_algorithm=destinations_webhook_signature_algorithm,
            destinations_webhook_signature_content_template=destinations_webhook_signature_content_template,
            destinations_webhook_signature_encoding=destinations_webhook_signature_encoding,
            destinations_webhook_signature_header_name=destinations_webhook_signature_header_name,
            destinations_webhook_signature_header_template=destinations_webhook_signature_header_template,
            destinations_webhook_signature_secret_encoding=destinations_webhook_signature_secret_encoding,
            destinations_webhook_signature_secret_prefix=destinations_webhook_signature_secret_prefix,
            destinations_webhook_signing_secret_template=destinations_webhook_signing_secret_template,
            destinations_webhook_timestamp_format=destinations_webhook_timestamp_format,
            destinations_webhook_timestamp_header_name=destinations_webhook_timestamp_header_name,
            destinations_webhook_topic_header_name=destinations_webhook_topic_header_name,
            http_user_agent=http_user_agent,
            idgen_attempt_prefix=idgen_attempt_prefix,
            idgen_destination_prefix=idgen_destination_prefix,
            idgen_event_prefix=idgen_event_prefix,
            idgen_type=idgen_type,
            max_destinations_per_tenant=max_destinations_per_tenant,
            portal_brand_color=portal_brand_color,
            portal_disable_outpost_branding=portal_disable_outpost_branding,
            portal_favicon_url=portal_favicon_url,
            portal_force_theme=portal_force_theme,
            portal_logo=portal_logo,
            portal_logo_dark=portal_logo_dark,
            portal_organization_name=portal_organization_name,
            portal_referer_url=portal_referer_url,
            portal_refresh_url=portal_refresh_url,
            portal_enable_destination_filter=portal_enable_destination_filter,
            portal_enable_webhook_custom_headers=portal_enable_webhook_custom_headers,
            retry_interval_seconds=retry_interval_seconds,
            max_retry_limit=max_retry_limit,
            retry_schedule=retry_schedule,
            otel_exporter_otlp_endpoint=otel_exporter_otlp_endpoint,
            otel_exporter_otlp_headers=otel_exporter_otlp_headers,
            otel_exporter_otlp_protocol=otel_exporter_otlp_protocol,
            otel_exporter_otlp_traces_endpoint=otel_exporter_otlp_traces_endpoint,
            otel_exporter_otlp_metrics_endpoint=otel_exporter_otlp_metrics_endpoint,
            otel_exporter_otlp_logs_endpoint=otel_exporter_otlp_logs_endpoint,
            otel_service_name=otel_service_name,
            publish_aws_sqs_access_key_id=publish_aws_sqs_access_key_id,
            publish_aws_sqs_endpoint=publish_aws_sqs_endpoint,
            publish_aws_sqs_queue=publish_aws_sqs_queue,
            publish_aws_sqs_region=publish_aws_sqs_region,
            publish_aws_sqs_secret_access_key=publish_aws_sqs_secret_access_key,
            publish_azure_servicebus_connection_string=publish_azure_servicebus_connection_string,
            publish_azure_servicebus_subscription=publish_azure_servicebus_subscription,
            publish_azure_servicebus_topic=publish_azure_servicebus_topic,
            publish_gcp_pubsub_project=publish_gcp_pubsub_project,
            publish_gcp_pubsub_service_account_credentials=publish_gcp_pubsub_service_account_credentials,
            publish_gcp_pubsub_subscription=publish_gcp_pubsub_subscription,
            publish_gcp_pubsub_topic=publish_gcp_pubsub_topic,
            publish_rabbitmq_exchange=publish_rabbitmq_exchange,
            publish_rabbitmq_queue=publish_rabbitmq_queue,
            publish_rabbitmq_server_url=publish_rabbitmq_server_url,
            topics=topics,
            topics_allow_wildcards=topics_allow_wildcards,
            request_options=request_options,
        )
        return _response.data
