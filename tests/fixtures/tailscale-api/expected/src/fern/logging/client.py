

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.aws_external_id import AwsExternalId
from ..types.log_type import LogType
from ..types.logstream_endpoint_configuration import LogstreamEndpointConfiguration
from ..types.logstream_endpoint_configuration_compression_format import LogstreamEndpointConfigurationCompressionFormat
from ..types.logstream_endpoint_configuration_destination_type import LogstreamEndpointConfigurationDestinationType
from ..types.logstream_endpoint_configuration_s3authentication_type import (
    LogstreamEndpointConfigurationS3AuthenticationType,
)
from ..types.logstream_endpoint_publishing_status import LogstreamEndpointPublishingStatus
from .raw_client import AsyncRawLoggingClient, RawLoggingClient
from .types.list_configuration_audit_logs_request_event_item import ListConfigurationAuditLogsRequestEventItem
from .types.list_configuration_audit_logs_response import ListConfigurationAuditLogsResponse
from .types.list_network_flow_logs_response import ListNetworkFlowLogsResponse


OMIT = typing.cast(typing.Any, ...)


class LoggingClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLoggingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLoggingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLoggingClient
        """
        return self._raw_client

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
    ) -> ListConfigurationAuditLogsResponse:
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
        ListConfigurationAuditLogsResponse
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.logging.list_configuration_audit_logs(
            tailnet="example.com",
            start="2023-12-19T16:39:57-08:00",
            end="2023-12-22T02:15:23-08:00",
        )
        """
        _response = self._raw_client.list_configuration_audit_logs(
            tailnet, start=start, end=end, actor=actor, target=target, event=event, request_options=request_options
        )
        return _response.data

    def list_network_flow_logs(
        self, tailnet: str, *, start: str, end: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ListNetworkFlowLogsResponse:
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
        ListNetworkFlowLogsResponse
            Successful operation. The `logs` field contains an array of [NetworkFlowLog](#model/networkflowlog) objects.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.logging.list_network_flow_logs(
            tailnet="example.com",
            start="2023-12-19T16:39:57-08:00",
            end="2023-12-22T02:15:23-08:00",
        )
        """
        _response = self._raw_client.list_network_flow_logs(
            tailnet, start=start, end=end, request_options=request_options
        )
        return _response.data

    def get_log_streaming_status(
        self, tailnet: str, log_type: LogType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LogstreamEndpointPublishingStatus:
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
        LogstreamEndpointPublishingStatus
            Successful operation.

        Examples
        --------
        from fern import FernApi, LogType

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.logging.get_log_streaming_status(
            tailnet="example.com",
            log_type=LogType.CONFIGURATION,
        )
        """
        _response = self._raw_client.get_log_streaming_status(tailnet, log_type, request_options=request_options)
        return _response.data

    def get_log_streaming_configuration(
        self, tailnet: str, log_type: LogType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LogstreamEndpointConfiguration:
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
        LogstreamEndpointConfiguration
            Successful operation.

        Examples
        --------
        from fern import FernApi, LogType

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.logging.get_log_streaming_configuration(
            tailnet="example.com",
            log_type=LogType.CONFIGURATION,
        )
        """
        _response = self._raw_client.get_log_streaming_configuration(tailnet, log_type, request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi, LogstreamEndpointConfigurationDestinationType, LogType

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.logging.set_log_streaming_configuration(
            tailnet="example.com",
            log_type_=LogType.CONFIGURATION,
            destination_type=LogstreamEndpointConfigurationDestinationType.ELASTIC,
            url="http://100.71.134.73:80/config-log-datastream",
            user="myusername",
            token="mytoken",
        )
        """
        _response = self._raw_client.set_log_streaming_configuration(
            tailnet,
            log_type_,
            log_type=log_type,
            destination_type=destination_type,
            url=url,
            user=user,
            upload_period_minutes=upload_period_minutes,
            compression_format=compression_format,
            token=token,
            s3bucket=s3bucket,
            s3region=s3region,
            s3key_prefix=s3key_prefix,
            s3authentication_type=s3authentication_type,
            s3access_key_id=s3access_key_id,
            s3secret_access_key=s3secret_access_key,
            s3role_arn=s3role_arn,
            s3external_id=s3external_id,
            gcs_bucket=gcs_bucket,
            gcs_key_prefix=gcs_key_prefix,
            gcs_scopes=gcs_scopes,
            gcs_credentials=gcs_credentials,
            request_options=request_options,
        )
        return _response.data

    def disable_log_streaming(
        self, tailnet: str, log_type: LogType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi, LogType

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.logging.disable_log_streaming(
            tailnet="example.com",
            log_type=LogType.CONFIGURATION,
        )
        """
        _response = self._raw_client.disable_log_streaming(tailnet, log_type, request_options=request_options)
        return _response.data

    def get_aws_external_id(
        self,
        tailnet: str,
        *,
        reusable: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AwsExternalId:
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
        AwsExternalId
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.logging.get_aws_external_id(
            tailnet="example.com",
            reusable=True,
        )
        """
        _response = self._raw_client.get_aws_external_id(tailnet, reusable=reusable, request_options=request_options)
        return _response.data

    def validate_aws_external_id(
        self,
        tailnet: str,
        id: str,
        *,
        role_arn: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.logging.validate_aws_external_id(
            tailnet="example.com",
            id="60fe9ce7-7791-4ab3-ab34-4294f5972725",
            role_arn="arn:aws:iam::000000000000:role/tailscale-log-writer",
        )
        """
        _response = self._raw_client.validate_aws_external_id(
            tailnet, id, role_arn=role_arn, request_options=request_options
        )
        return _response.data


class AsyncLoggingClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLoggingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLoggingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLoggingClient
        """
        return self._raw_client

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
    ) -> ListConfigurationAuditLogsResponse:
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
        ListConfigurationAuditLogsResponse
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.logging.list_configuration_audit_logs(
                tailnet="example.com",
                start="2023-12-19T16:39:57-08:00",
                end="2023-12-22T02:15:23-08:00",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_configuration_audit_logs(
            tailnet, start=start, end=end, actor=actor, target=target, event=event, request_options=request_options
        )
        return _response.data

    async def list_network_flow_logs(
        self, tailnet: str, *, start: str, end: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ListNetworkFlowLogsResponse:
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
        ListNetworkFlowLogsResponse
            Successful operation. The `logs` field contains an array of [NetworkFlowLog](#model/networkflowlog) objects.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.logging.list_network_flow_logs(
                tailnet="example.com",
                start="2023-12-19T16:39:57-08:00",
                end="2023-12-22T02:15:23-08:00",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_network_flow_logs(
            tailnet, start=start, end=end, request_options=request_options
        )
        return _response.data

    async def get_log_streaming_status(
        self, tailnet: str, log_type: LogType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LogstreamEndpointPublishingStatus:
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
        LogstreamEndpointPublishingStatus
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, LogType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.logging.get_log_streaming_status(
                tailnet="example.com",
                log_type=LogType.CONFIGURATION,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_log_streaming_status(tailnet, log_type, request_options=request_options)
        return _response.data

    async def get_log_streaming_configuration(
        self, tailnet: str, log_type: LogType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LogstreamEndpointConfiguration:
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
        LogstreamEndpointConfiguration
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, LogType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.logging.get_log_streaming_configuration(
                tailnet="example.com",
                log_type=LogType.CONFIGURATION,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_log_streaming_configuration(
            tailnet, log_type, request_options=request_options
        )
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            LogstreamEndpointConfigurationDestinationType,
            LogType,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.logging.set_log_streaming_configuration(
                tailnet="example.com",
                log_type_=LogType.CONFIGURATION,
                destination_type=LogstreamEndpointConfigurationDestinationType.ELASTIC,
                url="http://100.71.134.73:80/config-log-datastream",
                user="myusername",
                token="mytoken",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_log_streaming_configuration(
            tailnet,
            log_type_,
            log_type=log_type,
            destination_type=destination_type,
            url=url,
            user=user,
            upload_period_minutes=upload_period_minutes,
            compression_format=compression_format,
            token=token,
            s3bucket=s3bucket,
            s3region=s3region,
            s3key_prefix=s3key_prefix,
            s3authentication_type=s3authentication_type,
            s3access_key_id=s3access_key_id,
            s3secret_access_key=s3secret_access_key,
            s3role_arn=s3role_arn,
            s3external_id=s3external_id,
            gcs_bucket=gcs_bucket,
            gcs_key_prefix=gcs_key_prefix,
            gcs_scopes=gcs_scopes,
            gcs_credentials=gcs_credentials,
            request_options=request_options,
        )
        return _response.data

    async def disable_log_streaming(
        self, tailnet: str, log_type: LogType, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, LogType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.logging.disable_log_streaming(
                tailnet="example.com",
                log_type=LogType.CONFIGURATION,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disable_log_streaming(tailnet, log_type, request_options=request_options)
        return _response.data

    async def get_aws_external_id(
        self,
        tailnet: str,
        *,
        reusable: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AwsExternalId:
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
        AwsExternalId
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.logging.get_aws_external_id(
                tailnet="example.com",
                reusable=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_aws_external_id(
            tailnet, reusable=reusable, request_options=request_options
        )
        return _response.data

    async def validate_aws_external_id(
        self,
        tailnet: str,
        id: str,
        *,
        role_arn: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.logging.validate_aws_external_id(
                tailnet="example.com",
                id="60fe9ce7-7791-4ab3-ab34-4294f5972725",
                role_arn="arn:aws:iam::000000000000:role/tailscale-log-writer",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.validate_aws_external_id(
            tailnet, id, role_arn=role_arn, request_options=request_options
        )
        return _response.data
