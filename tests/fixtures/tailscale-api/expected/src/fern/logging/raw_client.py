

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_gateway_error import BadGatewayError
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.aws_external_id import AwsExternalId
from ..types.error import Error
from ..types.log_type import LogType
from ..types.logstream_endpoint_configuration import LogstreamEndpointConfiguration
from ..types.logstream_endpoint_configuration_compression_format import LogstreamEndpointConfigurationCompressionFormat
from ..types.logstream_endpoint_configuration_destination_type import LogstreamEndpointConfigurationDestinationType
from ..types.logstream_endpoint_configuration_s3authentication_type import (
    LogstreamEndpointConfigurationS3AuthenticationType,
)
from ..types.logstream_endpoint_publishing_status import LogstreamEndpointPublishingStatus
from ..types.unprocessable_entity_error_body import UnprocessableEntityErrorBody
from .types.list_configuration_audit_logs_request_event_item import ListConfigurationAuditLogsRequestEventItem
from .types.list_configuration_audit_logs_response import ListConfigurationAuditLogsResponse
from .types.list_network_flow_logs_response import ListNetworkFlowLogsResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawLoggingClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_configuration_audit_logs(
        self,
        tailnet: str,
        *,
        start: str,
        end: str,
        actor: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        target: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        event: typing.Optional[
            typing.Union[
                ListConfigurationAuditLogsRequestEventItem, typing.Sequence[ListConfigurationAuditLogsRequestEventItem]
            ]
        ] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListConfigurationAuditLogsResponse]:
        """
        List all configuration audit logs for a tailnet.

        OAuth Scope: `logs:configuration:read`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        start : str
            The start of the time window for which to retrieve logs, in RFC 3339 format.

        end : str
            The end of the time window for which to retrieve logs, in RFC 3339 format.

        actor : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            List of filters on actors, either exact actor IDs or a wildcard search on login name or display name indicated as `~search`.

        target : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            List of target elements for which to filter, attempts to match any part of any of the targets to any of the given strings.

        event : typing.Optional[typing.Union[ListConfigurationAuditLogsRequestEventItem, typing.Sequence[ListConfigurationAuditLogsRequestEventItem]]]
            List of events for which to filter.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListConfigurationAuditLogsResponse]
            Successful operation.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/logging/configuration",
            method="GET",
            params={
                "start": start,
                "end": end,
                "actor": actor,
                "target": target,
                "event": event,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListConfigurationAuditLogsResponse,
                    parse_obj_as(
                        type_=ListConfigurationAuditLogsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def list_network_flow_logs(
        self, tailnet: str, *, start: str, end: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ListNetworkFlowLogsResponse]:
        """
        List all network flow logs for a tailnet.

        OAuth Scope: `logs:network:read`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        start : str
            The start of the time window for which to retrieve logs, in RFC 3339 format.

        end : str
            The end of the time window for which to retrieve logs, in RFC 3339 format.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListNetworkFlowLogsResponse]
            Successful operation. The `logs` field contains an array of [NetworkFlowLog](#model/networkflowlog) objects.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/logging/network",
            method="GET",
            params={
                "start": start,
                "end": end,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListNetworkFlowLogsResponse,
                    parse_obj_as(
                        type_=ListNetworkFlowLogsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def get_log_streaming_status(
        self, tailnet: str, log_type: LogType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[LogstreamEndpointPublishingStatus]:
        """
        Retrieve the log streaming status for the provided log type.

        OAuth Scope: `log_streaming:read`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        log_type : LogType
            The type of log.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LogstreamEndpointPublishingStatus]
            Successful operation.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/logging/{encode_path_param(log_type)}/stream/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LogstreamEndpointPublishingStatus,
                    parse_obj_as(
                        type_=LogstreamEndpointPublishingStatus,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def get_log_streaming_configuration(
        self, tailnet: str, log_type: LogType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[LogstreamEndpointConfiguration]:
        """
        Retrieve the log streaming configuration for the provided log type.

        OAuth Scope: `log_streaming:read`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        log_type : LogType
            The type of log.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LogstreamEndpointConfiguration]
            Successful operation.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/logging/{encode_path_param(log_type)}/stream",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LogstreamEndpointConfiguration,
                    parse_obj_as(
                        type_=LogstreamEndpointConfiguration,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def set_log_streaming_configuration(
        self,
        tailnet: str,
        log_type_: LogType,
        *,
        log_type: typing.Optional[LogType] = OMIT,
        destination_type: typing.Optional[LogstreamEndpointConfigurationDestinationType] = OMIT,
        url: typing.Optional[str] = OMIT,
        user: typing.Optional[str] = OMIT,
        upload_period_minutes: typing.Optional[int] = OMIT,
        compression_format: typing.Optional[LogstreamEndpointConfigurationCompressionFormat] = OMIT,
        token: typing.Optional[str] = OMIT,
        s3bucket: typing.Optional[str] = OMIT,
        s3region: typing.Optional[str] = OMIT,
        s3key_prefix: typing.Optional[str] = OMIT,
        s3authentication_type: typing.Optional[LogstreamEndpointConfigurationS3AuthenticationType] = OMIT,
        s3access_key_id: typing.Optional[str] = OMIT,
        s3secret_access_key: typing.Optional[str] = OMIT,
        s3role_arn: typing.Optional[str] = OMIT,
        s3external_id: typing.Optional[str] = OMIT,
        gcs_bucket: typing.Optional[str] = OMIT,
        gcs_key_prefix: typing.Optional[str] = OMIT,
        gcs_scopes: typing.Optional[typing.Sequence[str]] = OMIT,
        gcs_credentials: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Set the log streaming configuration for the provided log type.

        OAuth Scope: `log_streaming`. `device_invites` and `policy_file` are also required if streaming to a [private endpoint](https://tailscale.com/kb/1255/log-streaming#private-endpoints).

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        log_type_ : LogType
            The type of log.

        log_type : typing.Optional[LogType]
            The type of log that is streamed to this endpoint.

        destination_type : typing.Optional[LogstreamEndpointConfigurationDestinationType]
            The type of system to which logs are being streamed.

        url : typing.Optional[str]
            The URL to which log streams are being posted. If the DestinationType is `s3`, the URL may be (and often is) empty to use the official Amazon S3 endpoint.

        user : typing.Optional[str]
            The username with which log streams to this endpoint are authenticated.

        upload_period_minutes : typing.Optional[int]
            An optional number of minutes to wait in between uploading new logs. If the quantity of logs does not fit within a single upload, multiple uploads will be made.

        compression_format : typing.Optional[LogstreamEndpointConfigurationCompressionFormat]
            The compression algorithm with which to compress logs. `none` disables compression. Defaults to `none`.

        token : typing.Optional[str]
            The token/password with which log streams to this endpoint should be authenticated.

        s3bucket : typing.Optional[str]
            The S3 bucket name. Required if the destinationType is `s3`.

        s3region : typing.Optional[str]
            The region in which the S3 bucket is located. Required if the destinationType is `s3`.

        s3key_prefix : typing.Optional[str]
            An optional S3 key prefix to prepend to the auto-generated S3 key name.

        s3authentication_type : typing.Optional[LogstreamEndpointConfigurationS3AuthenticationType]
            What type of authentication to use for S3. Required if the destinationType is `s3`. Tailscale recommends using `rolearn`. See [Amazon documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_third-party.html).

        s3access_key_id : typing.Optional[str]
            The S3 access key ID. Required if the destinationType is `s3` and `authenticationType` is `accesskey`.

        s3secret_access_key : typing.Optional[str]
            The S3 secret access key. Required if the destinationType is `s3` and `authenticationType` is `accesskey`.

        s3role_arn : typing.Optional[str]
            The Role ARN that Tailscale should supply to AWS when authenticating using role-based authentication. Required if the destinationType is `s3` and `authenticationType` is `rolearn`.

        s3external_id : typing.Optional[str]
            The AWS external id that Tailscale supplies when authenticating using role-based authentication. Populated if the destinationType is `s3` and `authenticationType` is `rolearn`. This corresponds to the `externalId` field obtained from [tailnet/{tailnet}/aws-external-id](#tag/logging/POST/tailnet/{tailnet}/aws-external-id).

        gcs_bucket : typing.Optional[str]
            The GCS bucket name. Required if the destinationType is `gcs`.

        gcs_key_prefix : typing.Optional[str]
            An optional GCS key prefix to append to the GCS bucket name.

        gcs_scopes : typing.Optional[typing.Sequence[str]]
            The GCS scopes needed to be able to write to the GCS bucket.

        gcs_credentials : typing.Optional[str]
            The JSON workload identity credentials from GCS needed for accessing the GCS account.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/logging/{encode_path_param(log_type_)}/stream",
            method="PUT",
            json={
                "logType": log_type,
                "destinationType": destination_type,
                "url": url,
                "user": user,
                "uploadPeriodMinutes": upload_period_minutes,
                "compressionFormat": compression_format,
                "token": token,
                "s3Bucket": s3bucket,
                "s3Region": s3region,
                "s3KeyPrefix": s3key_prefix,
                "s3AuthenticationType": s3authentication_type,
                "s3AccessKeyId": s3access_key_id,
                "s3SecretAccessKey": s3secret_access_key,
                "s3RoleArn": s3role_arn,
                "s3ExternalId": s3external_id,
                "gcsBucket": gcs_bucket,
                "gcsKeyPrefix": gcs_key_prefix,
                "gcsScopes": gcs_scopes,
                "gcsCredentials": gcs_credentials,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def disable_log_streaming(
        self, tailnet: str, log_type: LogType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete the log streaming configuration for the provided log type.

        OAuth Scope: `log_streaming`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        log_type : LogType
            The type of log.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/logging/{encode_path_param(log_type)}/stream",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def get_aws_external_id(
        self,
        tailnet: str,
        *,
        reusable: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AwsExternalId]:
        """
        Get an AWS external id to use for streaming tailnet logs to S3 using role-based authentication,
        creating a new one for this tailnet when necessary.

        OAuth Scope: `log_streaming`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        reusable : typing.Optional[bool]
            If set to true, this same AWS external id will be returned on future calls to this endpoint, if and only if those calls also mark `reusable` as true, and the ID has not yet been linked with an AWS account.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AwsExternalId]
            Successful operation.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/aws-external-id",
            method="POST",
            json={
                "reusable": reusable,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AwsExternalId,
                    parse_obj_as(
                        type_=AwsExternalId,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def validate_aws_external_id(
        self,
        tailnet: str,
        id: str,
        *,
        role_arn: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Validate that Tailscale can assume your IAM role with (and only with)
        this external ID.

        OAuth Scope: `log_streaming`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        id : str
            The AWS external ID to validate.

        role_arn : typing.Optional[str]
            ARN of the AWS IAM role to validate with this external ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/aws-external-id/{encode_path_param(id)}/validate-aws-trust-policy",
            method="POST",
            json={
                "roleArn": role_arn,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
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


class AsyncRawLoggingClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_configuration_audit_logs(
        self,
        tailnet: str,
        *,
        start: str,
        end: str,
        actor: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        target: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        event: typing.Optional[
            typing.Union[
                ListConfigurationAuditLogsRequestEventItem, typing.Sequence[ListConfigurationAuditLogsRequestEventItem]
            ]
        ] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListConfigurationAuditLogsResponse]:
        """
        List all configuration audit logs for a tailnet.

        OAuth Scope: `logs:configuration:read`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        start : str
            The start of the time window for which to retrieve logs, in RFC 3339 format.

        end : str
            The end of the time window for which to retrieve logs, in RFC 3339 format.

        actor : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            List of filters on actors, either exact actor IDs or a wildcard search on login name or display name indicated as `~search`.

        target : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            List of target elements for which to filter, attempts to match any part of any of the targets to any of the given strings.

        event : typing.Optional[typing.Union[ListConfigurationAuditLogsRequestEventItem, typing.Sequence[ListConfigurationAuditLogsRequestEventItem]]]
            List of events for which to filter.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListConfigurationAuditLogsResponse]
            Successful operation.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/logging/configuration",
            method="GET",
            params={
                "start": start,
                "end": end,
                "actor": actor,
                "target": target,
                "event": event,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListConfigurationAuditLogsResponse,
                    parse_obj_as(
                        type_=ListConfigurationAuditLogsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def list_network_flow_logs(
        self, tailnet: str, *, start: str, end: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ListNetworkFlowLogsResponse]:
        """
        List all network flow logs for a tailnet.

        OAuth Scope: `logs:network:read`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        start : str
            The start of the time window for which to retrieve logs, in RFC 3339 format.

        end : str
            The end of the time window for which to retrieve logs, in RFC 3339 format.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListNetworkFlowLogsResponse]
            Successful operation. The `logs` field contains an array of [NetworkFlowLog](#model/networkflowlog) objects.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/logging/network",
            method="GET",
            params={
                "start": start,
                "end": end,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListNetworkFlowLogsResponse,
                    parse_obj_as(
                        type_=ListNetworkFlowLogsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def get_log_streaming_status(
        self, tailnet: str, log_type: LogType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[LogstreamEndpointPublishingStatus]:
        """
        Retrieve the log streaming status for the provided log type.

        OAuth Scope: `log_streaming:read`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        log_type : LogType
            The type of log.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LogstreamEndpointPublishingStatus]
            Successful operation.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/logging/{encode_path_param(log_type)}/stream/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LogstreamEndpointPublishingStatus,
                    parse_obj_as(
                        type_=LogstreamEndpointPublishingStatus,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 502:
                raise BadGatewayError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def get_log_streaming_configuration(
        self, tailnet: str, log_type: LogType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[LogstreamEndpointConfiguration]:
        """
        Retrieve the log streaming configuration for the provided log type.

        OAuth Scope: `log_streaming:read`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        log_type : LogType
            The type of log.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LogstreamEndpointConfiguration]
            Successful operation.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/logging/{encode_path_param(log_type)}/stream",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LogstreamEndpointConfiguration,
                    parse_obj_as(
                        type_=LogstreamEndpointConfiguration,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def set_log_streaming_configuration(
        self,
        tailnet: str,
        log_type_: LogType,
        *,
        log_type: typing.Optional[LogType] = OMIT,
        destination_type: typing.Optional[LogstreamEndpointConfigurationDestinationType] = OMIT,
        url: typing.Optional[str] = OMIT,
        user: typing.Optional[str] = OMIT,
        upload_period_minutes: typing.Optional[int] = OMIT,
        compression_format: typing.Optional[LogstreamEndpointConfigurationCompressionFormat] = OMIT,
        token: typing.Optional[str] = OMIT,
        s3bucket: typing.Optional[str] = OMIT,
        s3region: typing.Optional[str] = OMIT,
        s3key_prefix: typing.Optional[str] = OMIT,
        s3authentication_type: typing.Optional[LogstreamEndpointConfigurationS3AuthenticationType] = OMIT,
        s3access_key_id: typing.Optional[str] = OMIT,
        s3secret_access_key: typing.Optional[str] = OMIT,
        s3role_arn: typing.Optional[str] = OMIT,
        s3external_id: typing.Optional[str] = OMIT,
        gcs_bucket: typing.Optional[str] = OMIT,
        gcs_key_prefix: typing.Optional[str] = OMIT,
        gcs_scopes: typing.Optional[typing.Sequence[str]] = OMIT,
        gcs_credentials: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Set the log streaming configuration for the provided log type.

        OAuth Scope: `log_streaming`. `device_invites` and `policy_file` are also required if streaming to a [private endpoint](https://tailscale.com/kb/1255/log-streaming#private-endpoints).

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        log_type_ : LogType
            The type of log.

        log_type : typing.Optional[LogType]
            The type of log that is streamed to this endpoint.

        destination_type : typing.Optional[LogstreamEndpointConfigurationDestinationType]
            The type of system to which logs are being streamed.

        url : typing.Optional[str]
            The URL to which log streams are being posted. If the DestinationType is `s3`, the URL may be (and often is) empty to use the official Amazon S3 endpoint.

        user : typing.Optional[str]
            The username with which log streams to this endpoint are authenticated.

        upload_period_minutes : typing.Optional[int]
            An optional number of minutes to wait in between uploading new logs. If the quantity of logs does not fit within a single upload, multiple uploads will be made.

        compression_format : typing.Optional[LogstreamEndpointConfigurationCompressionFormat]
            The compression algorithm with which to compress logs. `none` disables compression. Defaults to `none`.

        token : typing.Optional[str]
            The token/password with which log streams to this endpoint should be authenticated.

        s3bucket : typing.Optional[str]
            The S3 bucket name. Required if the destinationType is `s3`.

        s3region : typing.Optional[str]
            The region in which the S3 bucket is located. Required if the destinationType is `s3`.

        s3key_prefix : typing.Optional[str]
            An optional S3 key prefix to prepend to the auto-generated S3 key name.

        s3authentication_type : typing.Optional[LogstreamEndpointConfigurationS3AuthenticationType]
            What type of authentication to use for S3. Required if the destinationType is `s3`. Tailscale recommends using `rolearn`. See [Amazon documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_third-party.html).

        s3access_key_id : typing.Optional[str]
            The S3 access key ID. Required if the destinationType is `s3` and `authenticationType` is `accesskey`.

        s3secret_access_key : typing.Optional[str]
            The S3 secret access key. Required if the destinationType is `s3` and `authenticationType` is `accesskey`.

        s3role_arn : typing.Optional[str]
            The Role ARN that Tailscale should supply to AWS when authenticating using role-based authentication. Required if the destinationType is `s3` and `authenticationType` is `rolearn`.

        s3external_id : typing.Optional[str]
            The AWS external id that Tailscale supplies when authenticating using role-based authentication. Populated if the destinationType is `s3` and `authenticationType` is `rolearn`. This corresponds to the `externalId` field obtained from [tailnet/{tailnet}/aws-external-id](#tag/logging/POST/tailnet/{tailnet}/aws-external-id).

        gcs_bucket : typing.Optional[str]
            The GCS bucket name. Required if the destinationType is `gcs`.

        gcs_key_prefix : typing.Optional[str]
            An optional GCS key prefix to append to the GCS bucket name.

        gcs_scopes : typing.Optional[typing.Sequence[str]]
            The GCS scopes needed to be able to write to the GCS bucket.

        gcs_credentials : typing.Optional[str]
            The JSON workload identity credentials from GCS needed for accessing the GCS account.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/logging/{encode_path_param(log_type_)}/stream",
            method="PUT",
            json={
                "logType": log_type,
                "destinationType": destination_type,
                "url": url,
                "user": user,
                "uploadPeriodMinutes": upload_period_minutes,
                "compressionFormat": compression_format,
                "token": token,
                "s3Bucket": s3bucket,
                "s3Region": s3region,
                "s3KeyPrefix": s3key_prefix,
                "s3AuthenticationType": s3authentication_type,
                "s3AccessKeyId": s3access_key_id,
                "s3SecretAccessKey": s3secret_access_key,
                "s3RoleArn": s3role_arn,
                "s3ExternalId": s3external_id,
                "gcsBucket": gcs_bucket,
                "gcsKeyPrefix": gcs_key_prefix,
                "gcsScopes": gcs_scopes,
                "gcsCredentials": gcs_credentials,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def disable_log_streaming(
        self, tailnet: str, log_type: LogType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete the log streaming configuration for the provided log type.

        OAuth Scope: `log_streaming`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        log_type : LogType
            The type of log.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/logging/{encode_path_param(log_type)}/stream",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def get_aws_external_id(
        self,
        tailnet: str,
        *,
        reusable: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AwsExternalId]:
        """
        Get an AWS external id to use for streaming tailnet logs to S3 using role-based authentication,
        creating a new one for this tailnet when necessary.

        OAuth Scope: `log_streaming`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        reusable : typing.Optional[bool]
            If set to true, this same AWS external id will be returned on future calls to this endpoint, if and only if those calls also mark `reusable` as true, and the ID has not yet been linked with an AWS account.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AwsExternalId]
            Successful operation.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/aws-external-id",
            method="POST",
            json={
                "reusable": reusable,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AwsExternalId,
                    parse_obj_as(
                        type_=AwsExternalId,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def validate_aws_external_id(
        self,
        tailnet: str,
        id: str,
        *,
        role_arn: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Validate that Tailscale can assume your IAM role with (and only with)
        this external ID.

        OAuth Scope: `log_streaming`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        id : str
            The AWS external ID to validate.

        role_arn : typing.Optional[str]
            ARN of the AWS IAM role to validate with this external ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"tailnet/{encode_path_param(tailnet)}/aws-external-id/{encode_path_param(id)}/validate-aws-trust-policy",
            method="POST",
            json={
                "roleArn": role_arn,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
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
