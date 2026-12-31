

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.internal_server_error import InternalServerError
from ..errors.unauthorized_error import UnauthorizedError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.internal_server_error_body import InternalServerErrorBody
from ..types.managed_config import ManagedConfig
from ..types.unauthorized import Unauthorized
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawConfigurationClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_managed_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ManagedConfig]:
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
        HttpResponse[ManagedConfig]
            Managed configuration.
        """
        _response = self._client_wrapper.httpx_client.request(
            "config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ManagedConfig,
                    parse_obj_as(
                        type_=ManagedConfig,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[ManagedConfig]:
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
        HttpResponse[ManagedConfig]
            Updated managed configuration.
        """
        _response = self._client_wrapper.httpx_client.request(
            "config",
            method="PATCH",
            json={
                "ALERT_AUTO_DISABLE_DESTINATION": alert_auto_disable_destination,
                "ALERT_CONSECUTIVE_FAILURE_COUNT": alert_consecutive_failure_count,
                "ALERT_EXHAUSTED_RETRIES_WINDOW_SECONDS": alert_exhausted_retries_window_seconds,
                "DELIVERY_TIMEOUT_SECONDS": delivery_timeout_seconds,
                "DESTINATIONS_AWS_KINESIS_METADATA_IN_PAYLOAD": destinations_aws_kinesis_metadata_in_payload,
                "DESTINATIONS_INCLUDE_MILLISECOND_TIMESTAMP": destinations_include_millisecond_timestamp,
                "DESTINATIONS_WEBHOOK_COMPAT_HEADERS": destinations_webhook_compat_headers,
                "DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_ALGORITHM": destinations_webhook_compat_signature_algorithm,
                "DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_CONTENT_TEMPLATE": destinations_webhook_compat_signature_content_template,
                "DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_ENCODING": destinations_webhook_compat_signature_encoding,
                "DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_HEADER_NAME": destinations_webhook_compat_signature_header_name,
                "DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_HEADER_TEMPLATE": destinations_webhook_compat_signature_header_template,
                "DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_SECRET_ENCODING": destinations_webhook_compat_signature_secret_encoding,
                "DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_SECRET_PREFIX": destinations_webhook_compat_signature_secret_prefix,
                "DESTINATIONS_WEBHOOK_EVENT_ID_HEADER_NAME": destinations_webhook_event_id_header_name,
                "DESTINATIONS_WEBHOOK_HEADER_PREFIX": destinations_webhook_header_prefix,
                "DESTINATIONS_WEBHOOK_MODE": destinations_webhook_mode,
                "DESTINATIONS_WEBHOOK_PROXY_URL": destinations_webhook_proxy_url,
                "DESTINATIONS_WEBHOOK_SIGNATURE_ALGORITHM": destinations_webhook_signature_algorithm,
                "DESTINATIONS_WEBHOOK_SIGNATURE_CONTENT_TEMPLATE": destinations_webhook_signature_content_template,
                "DESTINATIONS_WEBHOOK_SIGNATURE_ENCODING": destinations_webhook_signature_encoding,
                "DESTINATIONS_WEBHOOK_SIGNATURE_HEADER_NAME": destinations_webhook_signature_header_name,
                "DESTINATIONS_WEBHOOK_SIGNATURE_HEADER_TEMPLATE": destinations_webhook_signature_header_template,
                "DESTINATIONS_WEBHOOK_SIGNATURE_SECRET_ENCODING": destinations_webhook_signature_secret_encoding,
                "DESTINATIONS_WEBHOOK_SIGNATURE_SECRET_PREFIX": destinations_webhook_signature_secret_prefix,
                "DESTINATIONS_WEBHOOK_SIGNING_SECRET_TEMPLATE": destinations_webhook_signing_secret_template,
                "DESTINATIONS_WEBHOOK_TIMESTAMP_FORMAT": destinations_webhook_timestamp_format,
                "DESTINATIONS_WEBHOOK_TIMESTAMP_HEADER_NAME": destinations_webhook_timestamp_header_name,
                "DESTINATIONS_WEBHOOK_TOPIC_HEADER_NAME": destinations_webhook_topic_header_name,
                "HTTP_USER_AGENT": http_user_agent,
                "IDGEN_ATTEMPT_PREFIX": idgen_attempt_prefix,
                "IDGEN_DESTINATION_PREFIX": idgen_destination_prefix,
                "IDGEN_EVENT_PREFIX": idgen_event_prefix,
                "IDGEN_TYPE": idgen_type,
                "MAX_DESTINATIONS_PER_TENANT": max_destinations_per_tenant,
                "PORTAL_BRAND_COLOR": portal_brand_color,
                "PORTAL_DISABLE_OUTPOST_BRANDING": portal_disable_outpost_branding,
                "PORTAL_FAVICON_URL": portal_favicon_url,
                "PORTAL_FORCE_THEME": portal_force_theme,
                "PORTAL_LOGO": portal_logo,
                "PORTAL_LOGO_DARK": portal_logo_dark,
                "PORTAL_ORGANIZATION_NAME": portal_organization_name,
                "PORTAL_REFERER_URL": portal_referer_url,
                "PORTAL_REFRESH_URL": portal_refresh_url,
                "PORTAL_ENABLE_DESTINATION_FILTER": portal_enable_destination_filter,
                "PORTAL_ENABLE_WEBHOOK_CUSTOM_HEADERS": portal_enable_webhook_custom_headers,
                "RETRY_INTERVAL_SECONDS": retry_interval_seconds,
                "MAX_RETRY_LIMIT": max_retry_limit,
                "RETRY_SCHEDULE": retry_schedule,
                "OTEL_EXPORTER_OTLP_ENDPOINT": otel_exporter_otlp_endpoint,
                "OTEL_EXPORTER_OTLP_HEADERS": otel_exporter_otlp_headers,
                "OTEL_EXPORTER_OTLP_PROTOCOL": otel_exporter_otlp_protocol,
                "OTEL_EXPORTER_OTLP_TRACES_ENDPOINT": otel_exporter_otlp_traces_endpoint,
                "OTEL_EXPORTER_OTLP_METRICS_ENDPOINT": otel_exporter_otlp_metrics_endpoint,
                "OTEL_EXPORTER_OTLP_LOGS_ENDPOINT": otel_exporter_otlp_logs_endpoint,
                "OTEL_SERVICE_NAME": otel_service_name,
                "PUBLISH_AWS_SQS_ACCESS_KEY_ID": publish_aws_sqs_access_key_id,
                "PUBLISH_AWS_SQS_ENDPOINT": publish_aws_sqs_endpoint,
                "PUBLISH_AWS_SQS_QUEUE": publish_aws_sqs_queue,
                "PUBLISH_AWS_SQS_REGION": publish_aws_sqs_region,
                "PUBLISH_AWS_SQS_SECRET_ACCESS_KEY": publish_aws_sqs_secret_access_key,
                "PUBLISH_AZURE_SERVICEBUS_CONNECTION_STRING": publish_azure_servicebus_connection_string,
                "PUBLISH_AZURE_SERVICEBUS_SUBSCRIPTION": publish_azure_servicebus_subscription,
                "PUBLISH_AZURE_SERVICEBUS_TOPIC": publish_azure_servicebus_topic,
                "PUBLISH_GCP_PUBSUB_PROJECT": publish_gcp_pubsub_project,
                "PUBLISH_GCP_PUBSUB_SERVICE_ACCOUNT_CREDENTIALS": publish_gcp_pubsub_service_account_credentials,
                "PUBLISH_GCP_PUBSUB_SUBSCRIPTION": publish_gcp_pubsub_subscription,
                "PUBLISH_GCP_PUBSUB_TOPIC": publish_gcp_pubsub_topic,
                "PUBLISH_RABBITMQ_EXCHANGE": publish_rabbitmq_exchange,
                "PUBLISH_RABBITMQ_QUEUE": publish_rabbitmq_queue,
                "PUBLISH_RABBITMQ_SERVER_URL": publish_rabbitmq_server_url,
                "TOPICS": topics,
                "TOPICS_ALLOW_WILDCARDS": topics_allow_wildcards,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ManagedConfig,
                    parse_obj_as(
                        type_=ManagedConfig,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawConfigurationClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_managed_config(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ManagedConfig]:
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
        AsyncHttpResponse[ManagedConfig]
            Managed configuration.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "config",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ManagedConfig,
                    parse_obj_as(
                        type_=ManagedConfig,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[ManagedConfig]:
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
        AsyncHttpResponse[ManagedConfig]
            Updated managed configuration.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "config",
            method="PATCH",
            json={
                "ALERT_AUTO_DISABLE_DESTINATION": alert_auto_disable_destination,
                "ALERT_CONSECUTIVE_FAILURE_COUNT": alert_consecutive_failure_count,
                "ALERT_EXHAUSTED_RETRIES_WINDOW_SECONDS": alert_exhausted_retries_window_seconds,
                "DELIVERY_TIMEOUT_SECONDS": delivery_timeout_seconds,
                "DESTINATIONS_AWS_KINESIS_METADATA_IN_PAYLOAD": destinations_aws_kinesis_metadata_in_payload,
                "DESTINATIONS_INCLUDE_MILLISECOND_TIMESTAMP": destinations_include_millisecond_timestamp,
                "DESTINATIONS_WEBHOOK_COMPAT_HEADERS": destinations_webhook_compat_headers,
                "DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_ALGORITHM": destinations_webhook_compat_signature_algorithm,
                "DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_CONTENT_TEMPLATE": destinations_webhook_compat_signature_content_template,
                "DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_ENCODING": destinations_webhook_compat_signature_encoding,
                "DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_HEADER_NAME": destinations_webhook_compat_signature_header_name,
                "DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_HEADER_TEMPLATE": destinations_webhook_compat_signature_header_template,
                "DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_SECRET_ENCODING": destinations_webhook_compat_signature_secret_encoding,
                "DESTINATIONS_WEBHOOK_COMPAT_SIGNATURE_SECRET_PREFIX": destinations_webhook_compat_signature_secret_prefix,
                "DESTINATIONS_WEBHOOK_EVENT_ID_HEADER_NAME": destinations_webhook_event_id_header_name,
                "DESTINATIONS_WEBHOOK_HEADER_PREFIX": destinations_webhook_header_prefix,
                "DESTINATIONS_WEBHOOK_MODE": destinations_webhook_mode,
                "DESTINATIONS_WEBHOOK_PROXY_URL": destinations_webhook_proxy_url,
                "DESTINATIONS_WEBHOOK_SIGNATURE_ALGORITHM": destinations_webhook_signature_algorithm,
                "DESTINATIONS_WEBHOOK_SIGNATURE_CONTENT_TEMPLATE": destinations_webhook_signature_content_template,
                "DESTINATIONS_WEBHOOK_SIGNATURE_ENCODING": destinations_webhook_signature_encoding,
                "DESTINATIONS_WEBHOOK_SIGNATURE_HEADER_NAME": destinations_webhook_signature_header_name,
                "DESTINATIONS_WEBHOOK_SIGNATURE_HEADER_TEMPLATE": destinations_webhook_signature_header_template,
                "DESTINATIONS_WEBHOOK_SIGNATURE_SECRET_ENCODING": destinations_webhook_signature_secret_encoding,
                "DESTINATIONS_WEBHOOK_SIGNATURE_SECRET_PREFIX": destinations_webhook_signature_secret_prefix,
                "DESTINATIONS_WEBHOOK_SIGNING_SECRET_TEMPLATE": destinations_webhook_signing_secret_template,
                "DESTINATIONS_WEBHOOK_TIMESTAMP_FORMAT": destinations_webhook_timestamp_format,
                "DESTINATIONS_WEBHOOK_TIMESTAMP_HEADER_NAME": destinations_webhook_timestamp_header_name,
                "DESTINATIONS_WEBHOOK_TOPIC_HEADER_NAME": destinations_webhook_topic_header_name,
                "HTTP_USER_AGENT": http_user_agent,
                "IDGEN_ATTEMPT_PREFIX": idgen_attempt_prefix,
                "IDGEN_DESTINATION_PREFIX": idgen_destination_prefix,
                "IDGEN_EVENT_PREFIX": idgen_event_prefix,
                "IDGEN_TYPE": idgen_type,
                "MAX_DESTINATIONS_PER_TENANT": max_destinations_per_tenant,
                "PORTAL_BRAND_COLOR": portal_brand_color,
                "PORTAL_DISABLE_OUTPOST_BRANDING": portal_disable_outpost_branding,
                "PORTAL_FAVICON_URL": portal_favicon_url,
                "PORTAL_FORCE_THEME": portal_force_theme,
                "PORTAL_LOGO": portal_logo,
                "PORTAL_LOGO_DARK": portal_logo_dark,
                "PORTAL_ORGANIZATION_NAME": portal_organization_name,
                "PORTAL_REFERER_URL": portal_referer_url,
                "PORTAL_REFRESH_URL": portal_refresh_url,
                "PORTAL_ENABLE_DESTINATION_FILTER": portal_enable_destination_filter,
                "PORTAL_ENABLE_WEBHOOK_CUSTOM_HEADERS": portal_enable_webhook_custom_headers,
                "RETRY_INTERVAL_SECONDS": retry_interval_seconds,
                "MAX_RETRY_LIMIT": max_retry_limit,
                "RETRY_SCHEDULE": retry_schedule,
                "OTEL_EXPORTER_OTLP_ENDPOINT": otel_exporter_otlp_endpoint,
                "OTEL_EXPORTER_OTLP_HEADERS": otel_exporter_otlp_headers,
                "OTEL_EXPORTER_OTLP_PROTOCOL": otel_exporter_otlp_protocol,
                "OTEL_EXPORTER_OTLP_TRACES_ENDPOINT": otel_exporter_otlp_traces_endpoint,
                "OTEL_EXPORTER_OTLP_METRICS_ENDPOINT": otel_exporter_otlp_metrics_endpoint,
                "OTEL_EXPORTER_OTLP_LOGS_ENDPOINT": otel_exporter_otlp_logs_endpoint,
                "OTEL_SERVICE_NAME": otel_service_name,
                "PUBLISH_AWS_SQS_ACCESS_KEY_ID": publish_aws_sqs_access_key_id,
                "PUBLISH_AWS_SQS_ENDPOINT": publish_aws_sqs_endpoint,
                "PUBLISH_AWS_SQS_QUEUE": publish_aws_sqs_queue,
                "PUBLISH_AWS_SQS_REGION": publish_aws_sqs_region,
                "PUBLISH_AWS_SQS_SECRET_ACCESS_KEY": publish_aws_sqs_secret_access_key,
                "PUBLISH_AZURE_SERVICEBUS_CONNECTION_STRING": publish_azure_servicebus_connection_string,
                "PUBLISH_AZURE_SERVICEBUS_SUBSCRIPTION": publish_azure_servicebus_subscription,
                "PUBLISH_AZURE_SERVICEBUS_TOPIC": publish_azure_servicebus_topic,
                "PUBLISH_GCP_PUBSUB_PROJECT": publish_gcp_pubsub_project,
                "PUBLISH_GCP_PUBSUB_SERVICE_ACCOUNT_CREDENTIALS": publish_gcp_pubsub_service_account_credentials,
                "PUBLISH_GCP_PUBSUB_SUBSCRIPTION": publish_gcp_pubsub_subscription,
                "PUBLISH_GCP_PUBSUB_TOPIC": publish_gcp_pubsub_topic,
                "PUBLISH_RABBITMQ_EXCHANGE": publish_rabbitmq_exchange,
                "PUBLISH_RABBITMQ_QUEUE": publish_rabbitmq_queue,
                "PUBLISH_RABBITMQ_SERVER_URL": publish_rabbitmq_server_url,
                "TOPICS": topics,
                "TOPICS_ALLOW_WILDCARDS": topics_allow_wildcards,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ManagedConfig,
                    parse_obj_as(
                        type_=ManagedConfig,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
