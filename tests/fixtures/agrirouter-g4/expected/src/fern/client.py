

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .environment import FernApiEnvironment
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.compatible_applications_response import CompatibleApplicationsResponse
from .types.endpoint import Endpoint
from .types.endpoint_capability import EndpointCapability
from .types.endpoint_subscription import EndpointSubscription
from .types.endpoint_type_to_create import EndpointTypeToCreate
from .types.endpoints_list_response import EndpointsListResponse
from .types.generic_event_data import GenericEventData
from .types.message_confirmation import MessageConfirmation
from .types.receive_events_request_types_item import ReceiveEventsRequestTypesItem
from .types.tenants_list_response import TenantsListResponse


OMIT = typing.cast(typing.Any, ...)


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : typing.Optional[str]
        The base url to use for requests from the client.

    environment : FernApiEnvironment
        The environment to use for requests from the client. from .environment import FernApiEnvironment



        Defaults to FernApiEnvironment.DEFAULT



    port : typing.Optional[str]
        Server URL variable for 'port'. Defaults to '8081'.

    token : typing.Union[str, typing.Callable[[], str]]
    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.Client]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import FernApi

    client = FernApi(
        token="YOUR_TOKEN",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        port: typing.Optional[str] = None,
        token: typing.Union[str, typing.Callable[[], str]],
        headers: typing.Optional[typing.Dict[str, str]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.Client] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        if port is not None:
            _port = port if port is not None else "8081"
            _environment_url_templates = {
                FernApiEnvironment.DEFAULT: "http://localhost:{port}",
            }
            _url_template = _environment_url_templates.get(environment, "http://localhost:{port}")
            if base_url is None:
                base_url = _url_template.format(port=_port)
        self._client_wrapper = SyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            token=token,
            headers=headers,
            httpx_client=httpx_client
            if httpx_client is not None
            else httpx.Client(timeout=_defaulted_timeout, follow_redirects=follow_redirects)
            if follow_redirects is not None
            else httpx.Client(timeout=_defaulted_timeout),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._raw_client = RawFernApi(client_wrapper=self._client_wrapper)

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def send_messages(
        self,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Send one or several messages via agrirouter to other endpoints.
        The payload is sent as a binary stream in the request body.
        If the payload is too large, it would be split into several messages
        by agrirouter itself, client does not need to care about doing that.
        Depending on size of the payload, result could be a single message
        or several messages in the target endpoint outboxes.

        Parameters
        ----------
        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
        """
        _response = self._raw_client.send_messages(request=request, request_options=request_options)
        return _response.data

    def receive_events(
        self,
        *,
        types: typing.Optional[
            typing.Union[ReceiveEventsRequestTypesItem, typing.Sequence[ReceiveEventsRequestTypesItem]]
        ] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[GenericEventData]:
        """
        Receive stream of events from the agrirouter outbox.
        The events are retrieved for every endpoint of an
        authorized application.

        These are possible event types:
        - MESSAGE_RECEIVED - when one message is received
        - FILE_RECEIVED - when chunked payload has been completely received
        - ENDPOINTS_LIST_CHANGED - when the list of endpoints in a tenant changes
        - AUTHORIZATION_ADDED - when a tenant authorization is newly added
        - AUTHORIZATION_REVOKED - when a tenant authorization is revoked

        These events are sent as Server-Sent Events (SSE), where one line
        prefixed "event:" would define event type and another line
        prefixed "data:" would contain the actual event data.

        See Server-Sent Events specification here:
        https://html.spec.whatwg.org/multipage/server-sent-events.html#server-sent-events

        For example:

        ```
        event: MESSAGE_RECEIVED
        data: {"messageId":"12345","timestamp":"2023-01-01T12:00:00Z"}
        ```

        In this API, `data` would always be JSON encoded object, every
        event data schema is defined in the `#/components/schemas`, with
        schema name always ending with `EventData`.

        Here is a table:

        | Event Type          | Schema                                                                     |
        |---------------------|----------------------------------------------------------------------------|
        | MESSAGE_RECEIVED    | [MessageReceivedEventData](#/components/schemas/MessageReceivedEventData)  |
        | FILE_RECEIVED       | [FileReceivedEventData](#/components/schemas/FileReceivedEventData)        |
        | ENDPOINT_DELETED    | [EndpointDeletedEventData](#/components/schemas/EndpointDeletedEventData)  |
        | ENDPOINTS_LIST_CHANGED | [EndpointsListChangedEventData](#/components/schemas/EndpointsListChangedEventData) |
        | AUTHORIZATION_ADDED | [AuthorizationAddedEventData](#/components/schemas/AuthorizationAddedEventData) |
        | AUTHORIZATION_REVOKED | [AuthorizationRevokedEventData](#/components/schemas/AuthorizationRevokedEventData) |

        Parameters
        ----------
        types : typing.Optional[typing.Union[ReceiveEventsRequestTypesItem, typing.Sequence[ReceiveEventsRequestTypesItem]]]
            Events type filter, if provided would limit the events returned to only those of the specified types.
            If not provided, all supported events will be streamed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[GenericEventData]
            Stream of events from agrirouter

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        response = client.receive_events()
        for chunk in response:
            yield chunk
        """
        with self._raw_client.receive_events(types=types, request_options=request_options) as r:
            yield from r.data

    def confirm_messages(
        self,
        *,
        agrirouter_tenant_id: str,
        confirmations: typing.Sequence[MessageConfirmation],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Confirm that messages have been received and processed by the application.
        Each confirmation carries a message ID and the endpoint ID that received it.
        The same message may be received by different endpoints and can be confirmed
        separately, either in the same request or in different ones.

        Parameters
        ----------
        agrirouter_tenant_id : str
            The farmer's tenant ID in relation to which communication is done.

        confirmations : typing.Sequence[MessageConfirmation]
            List of message confirmations.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, MessageConfirmation

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.confirm_messages(
            agrirouter_tenant_id="x-agrirouter-tenant-id",
            confirmations=[
                MessageConfirmation(
                    message_id="message_id",
                    endpoint_id="endpoint_id",
                )
            ],
        )
        """
        _response = self._raw_client.confirm_messages(
            agrirouter_tenant_id=agrirouter_tenant_id, confirmations=confirmations, request_options=request_options
        )
        return _response.data

    def list_tenant_endpoints(
        self, tenant_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EndpointsListResponse:
        """
        Returns the current list of endpoints in the tenant together with their
        capability information.

        For endpoints owned by the authorized application, this operation also
        returns route-derived maps describing which endpoints they can send to
        and receive from for each message type.

        This operation is tenant-scoped and is intended for inspecting or
        refreshing endpoint information for one already-known tenant. Use it
        for example if you cannot/do not want to persist information from the
        `ENDPOINT_LIST_CHANGED` event or if your frontend doesn't have access to that
        data.

        It is not intended as the primary application-start or global re-sync operation.
        For that purpose, use `GET /tenants`, which returns all currently
        authorized tenants together with their related endpoints.

        Parameters
        ----------
        tenant_id : str
            The farmer's tenant ID in relation to which this operation is performed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndpointsListResponse
            Tenant endpoints successfully retrieved

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.list_tenant_endpoints(
            tenant_id="tenantId",
        )
        """
        _response = self._raw_client.list_tenant_endpoints(tenant_id, request_options=request_options)
        return _response.data

    def list_authorized_tenants(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TenantsListResponse:
        """
        Returns all tenants for which the current application has an existing
        authorization together with the related endpoints known for each tenant.

        This operation is intended as the primary global synchronization
        endpoint, for example when an application starts, recovers after a
        crash, or otherwise needs to rebuild its complete tenant state.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TenantsListResponse
            Authorized tenants successfully retrieved

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.list_authorized_tenants()
        """
        _response = self._raw_client.list_authorized_tenants(request_options=request_options)
        return _response.data

    def list_compatible_applications(
        self, *, initiating_application_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> CompatibleApplicationsResponse:
        """
        Returns the catalog of applications whose declared capabilities are
        compatible with the application that would initiate the connection,
        i.e. messages could flow between them in at least one direction.
        Compatibility is computed from declared capabilities, so the result
        is available before any endpoint exists for the source.

        Parameters
        ----------
        initiating_application_id : str
            The initiating application to find compatible applications for.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CompatibleApplicationsResponse
            Compatible applications successfully retrieved

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.list_compatible_applications(
            initiating_application_id="initiating_application_id",
        )
        """
        _response = self._raw_client.list_compatible_applications(
            initiating_application_id=initiating_application_id, request_options=request_options
        )
        return _response.data

    def put_endpoint(
        self,
        external_id: str,
        *,
        agrirouter_tenant_id: str,
        application_id: str,
        software_version_id: str,
        capabilities: typing.Sequence[EndpointCapability],
        subscriptions: typing.Sequence[EndpointSubscription],
        endpoint_type: EndpointTypeToCreate,
        name: typing.Optional[str] = OMIT,
        allow_delete_by_user: typing.Optional[bool] = OMIT,
        connections_uri: typing.Optional[str] = OMIT,
        owner_endpoint_external_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Endpoint:
        """
        This resource could be used to create new endpoint or reconfigure existing one.

        Parameters
        ----------
        external_id : str
            Application-defined external ID of the endpoint. SHOULD be formatted as a
            URN as defined by RFC 8141 (e.g. `urn:my-app:endpoint:42`). The `urn:`
            prefix itself is optional for backwards compatibility, but the value must
            always contain a namespace identifier and a namespace-specific string
            separated by a colon. The URN namespace identifier and namespace-specific
            string allow applications to scope their endpoint IDs in a stable,
            globally unique way.

        agrirouter_tenant_id : str
            The farmer's tenant ID in relation to which communication is done.

        application_id : str
            The ID of the application that owns the endpoint

        software_version_id : str
            The ID of the software version that owns the endpoint

        capabilities : typing.Sequence[EndpointCapability]
            The effective capabilities of the endpoint, must be subset of the capabilities of software version.

        subscriptions : typing.Sequence[EndpointSubscription]

        endpoint_type : EndpointTypeToCreate

        name : typing.Optional[str]
            Optional name of the endpoint, for easier identification in agrirouter web interface.
            Does not have to be unique.
            If not specified, the name would be generated automatically.

            When provided, must be 1-200 characters long and may contain letters from any
            script, digits, spaces, and the following special characters: `-`, `_`, `.`, `,`, `:`, `@`.
            Names consisting only of whitespace are not allowed as well, which is not
            expressed in the regex pattern.

            It is not guaranteed that this "application-set" name would be used,
            because user may override it with "user-set" name in agrirouter web interface.
            Name send via this API cannot override "user-set" name, but
            it can update "application-set" name at any time and user can choose to
            switch name back to "application-set".

        allow_delete_by_user : typing.Optional[bool]
            Flag indicating whether the user is allowed to delete this endpoint.
            Note that even when this flag is not set, the user can still force deletion of the endpoint. Applications must handle the ENDPOINT_DELETED event on a best-effort basis. It is also possible that an endpoint is deleted immediately after creation due to a race with the user disconnecting the entire application, so applications should not rely on this flag to prevent endpoint deletion entirely.

        connections_uri : typing.Optional[str]
            URI pointing to where the user can manage the entity connected to this endpoint, e.g. to disconnect or delete equipment from an equipment vendor. When provided, this URI will be shown when the user attempts to delete the endpoint, instead of the usual deletion dialog, directing them to the vendor's management page.

        owner_endpoint_external_id : typing.Optional[str]
            Optional external ID of the endpoint that should own (be the parent of) this endpoint. The referenced owner endpoint must belong to the same tenant and the same application as this endpoint, otherwise the request is rejected.
            When the owner endpoint is deleted, the endpoints it owns are deleted as well.
            Note that the owner endpoint must already be processed internally. Since endpoint state is propagated asynchronously, an owner endpoint that was just created may not yet be resolvable

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Endpoint
            Endpoint was successfully updated

        Examples
        --------
        from fern import (
            EndpointCapability,
            EndpointCapabilityDirection,
            EndpointSubscription,
            EndpointTypeToCreate,
            FernApi,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.put_endpoint(
            external_id="externalId",
            agrirouter_tenant_id="x-agrirouter-tenant-id",
            application_id="application_id",
            software_version_id="software_version_id",
            capabilities=[
                EndpointCapability(
                    message_type="iso:11783:-10:taskdata:zip",
                    direction=EndpointCapabilityDirection.SEND,
                )
            ],
            subscriptions=[
                EndpointSubscription(
                    message_type="iso:11783:-10:taskdata:zip",
                )
            ],
            endpoint_type=EndpointTypeToCreate.CLOUD_SOFTWARE,
        )
        """
        _response = self._raw_client.put_endpoint(
            external_id,
            agrirouter_tenant_id=agrirouter_tenant_id,
            application_id=application_id,
            software_version_id=software_version_id,
            capabilities=capabilities,
            subscriptions=subscriptions,
            endpoint_type=endpoint_type,
            name=name,
            allow_delete_by_user=allow_delete_by_user,
            connections_uri=connections_uri,
            owner_endpoint_external_id=owner_endpoint_external_id,
            request_options=request_options,
        )
        return _response.data

    def delete_endpoint(
        self, external_id: str, *, agrirouter_tenant_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete endpoint by external ID. This would remove the endpoint from agrirouter and it would no longer receive messages.

        Parameters
        ----------
        external_id : str
            Application-defined external ID of the endpoint. SHOULD be formatted as a
            URN as defined by RFC 8141 (e.g. `urn:my-app:endpoint:42`). The `urn:`
            prefix itself is optional for backwards compatibility, but the value must
            always contain a namespace identifier and a namespace-specific string
            separated by a colon. The URN namespace identifier and namespace-specific
            string allow applications to scope their endpoint IDs in a stable,
            globally unique way.

        agrirouter_tenant_id : str
            The farmer's tenant ID in relation to which communication is done.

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
        client.delete_endpoint(
            external_id="externalId",
            agrirouter_tenant_id="x-agrirouter-tenant-id",
        )
        """
        _response = self._raw_client.delete_endpoint(
            external_id, agrirouter_tenant_id=agrirouter_tenant_id, request_options=request_options
        )
        return _response.data


def _make_default_async_client(
    timeout: typing.Optional[float],
    follow_redirects: typing.Optional[bool],
) -> httpx.AsyncClient:
    try:
        import httpx_aiohttp
    except ImportError:
        pass
    else:
        if follow_redirects is not None:
            return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout, follow_redirects=follow_redirects)
        return httpx_aiohttp.HttpxAiohttpClient(timeout=timeout)

    if follow_redirects is not None:
        return httpx.AsyncClient(timeout=timeout, follow_redirects=follow_redirects)
    return httpx.AsyncClient(timeout=timeout)


class AsyncFernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : typing.Optional[str]
        The base url to use for requests from the client.

    environment : FernApiEnvironment
        The environment to use for requests from the client. from .environment import FernApiEnvironment



        Defaults to FernApiEnvironment.DEFAULT



    port : typing.Optional[str]
        Server URL variable for 'port'. Defaults to '8081'.

    token : typing.Union[str, typing.Callable[[], str]]
    headers : typing.Optional[typing.Dict[str, str]]
        Additional headers to send with every request.

    async_token : typing.Optional[typing.Callable[[], typing.Awaitable[str]]]
        An async callable that returns a bearer token. Use this when token acquisition involves async I/O (e.g., refreshing tokens via an async HTTP client). When provided, this is used instead of the synchronous token for async requests.

    timeout : typing.Optional[float]
        The timeout to be used, in seconds, for requests. By default the timeout is 60 seconds, unless a custom httpx client is used, in which case this default is not enforced.

    max_retries : typing.Optional[int]
        The default maximum number of retries for failed requests. Defaults to 2. Per-request `max_retries` in `request_options` takes precedence over this value.

    stream_reconnection_enabled : typing.Optional[bool]
        Whether to automatically reconnect on stream disconnection for resumable streaming endpoints. Defaults to True. Per-request `stream_reconnection_enabled` in `request_options` takes precedence over this value.

    max_stream_reconnection_attempts : typing.Optional[int]
        The maximum number of reconnection attempts for resumable streaming endpoints. Defaults to no limit. Per-request `max_stream_reconnection_attempts` in `request_options` takes precedence over this value.

    follow_redirects : typing.Optional[bool]
        Whether the default httpx client follows redirects or not, this is irrelevant if a custom httpx client is passed in.

    httpx_client : typing.Optional[httpx.AsyncClient]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import AsyncFernApi

    client = AsyncFernApi(
        token="YOUR_TOKEN",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        port: typing.Optional[str] = None,
        token: typing.Union[str, typing.Callable[[], str]],
        headers: typing.Optional[typing.Dict[str, str]] = None,
        async_token: typing.Optional[typing.Callable[[], typing.Awaitable[str]]] = None,
        timeout: typing.Optional[float] = None,
        max_retries: typing.Optional[int] = None,
        stream_reconnection_enabled: typing.Optional[bool] = None,
        max_stream_reconnection_attempts: typing.Optional[int] = None,
        follow_redirects: typing.Optional[bool] = True,
        httpx_client: typing.Optional[httpx.AsyncClient] = None,
        logging: typing.Optional[typing.Union[LogConfig, Logger]] = None,
    ):
        _defaulted_timeout = timeout if timeout is not None else 60 if httpx_client is None else None
        _defaulted_max_retries = max_retries if max_retries is not None else 2
        if port is not None:
            _port = port if port is not None else "8081"
            _environment_url_templates = {
                FernApiEnvironment.DEFAULT: "http://localhost:{port}",
            }
            _url_template = _environment_url_templates.get(environment, "http://localhost:{port}")
            if base_url is None:
                base_url = _url_template.format(port=_port)
        self._client_wrapper = AsyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            token=token,
            headers=headers,
            async_token=async_token,
            httpx_client=httpx_client
            if httpx_client is not None
            else _make_default_async_client(timeout=_defaulted_timeout, follow_redirects=follow_redirects),
            timeout=_defaulted_timeout,
            max_retries=_defaulted_max_retries,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
            logging=logging,
        )
        self._raw_client = AsyncRawFernApi(client_wrapper=self._client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def send_messages(
        self,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Send one or several messages via agrirouter to other endpoints.
        The payload is sent as a binary stream in the request body.
        If the payload is too large, it would be split into several messages
        by agrirouter itself, client does not need to care about doing that.
        Depending on size of the payload, result could be a single message
        or several messages in the target endpoint outboxes.

        Parameters
        ----------
        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
        """
        _response = await self._raw_client.send_messages(request=request, request_options=request_options)
        return _response.data

    async def receive_events(
        self,
        *,
        types: typing.Optional[
            typing.Union[ReceiveEventsRequestTypesItem, typing.Sequence[ReceiveEventsRequestTypesItem]]
        ] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[GenericEventData]:
        """
        Receive stream of events from the agrirouter outbox.
        The events are retrieved for every endpoint of an
        authorized application.

        These are possible event types:
        - MESSAGE_RECEIVED - when one message is received
        - FILE_RECEIVED - when chunked payload has been completely received
        - ENDPOINTS_LIST_CHANGED - when the list of endpoints in a tenant changes
        - AUTHORIZATION_ADDED - when a tenant authorization is newly added
        - AUTHORIZATION_REVOKED - when a tenant authorization is revoked

        These events are sent as Server-Sent Events (SSE), where one line
        prefixed "event:" would define event type and another line
        prefixed "data:" would contain the actual event data.

        See Server-Sent Events specification here:
        https://html.spec.whatwg.org/multipage/server-sent-events.html#server-sent-events

        For example:

        ```
        event: MESSAGE_RECEIVED
        data: {"messageId":"12345","timestamp":"2023-01-01T12:00:00Z"}
        ```

        In this API, `data` would always be JSON encoded object, every
        event data schema is defined in the `#/components/schemas`, with
        schema name always ending with `EventData`.

        Here is a table:

        | Event Type          | Schema                                                                     |
        |---------------------|----------------------------------------------------------------------------|
        | MESSAGE_RECEIVED    | [MessageReceivedEventData](#/components/schemas/MessageReceivedEventData)  |
        | FILE_RECEIVED       | [FileReceivedEventData](#/components/schemas/FileReceivedEventData)        |
        | ENDPOINT_DELETED    | [EndpointDeletedEventData](#/components/schemas/EndpointDeletedEventData)  |
        | ENDPOINTS_LIST_CHANGED | [EndpointsListChangedEventData](#/components/schemas/EndpointsListChangedEventData) |
        | AUTHORIZATION_ADDED | [AuthorizationAddedEventData](#/components/schemas/AuthorizationAddedEventData) |
        | AUTHORIZATION_REVOKED | [AuthorizationRevokedEventData](#/components/schemas/AuthorizationRevokedEventData) |

        Parameters
        ----------
        types : typing.Optional[typing.Union[ReceiveEventsRequestTypesItem, typing.Sequence[ReceiveEventsRequestTypesItem]]]
            Events type filter, if provided would limit the events returned to only those of the specified types.
            If not provided, all supported events will be streamed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[GenericEventData]
            Stream of events from agrirouter

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = client.receive_events()
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.receive_events(types=types, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def confirm_messages(
        self,
        *,
        agrirouter_tenant_id: str,
        confirmations: typing.Sequence[MessageConfirmation],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Confirm that messages have been received and processed by the application.
        Each confirmation carries a message ID and the endpoint ID that received it.
        The same message may be received by different endpoints and can be confirmed
        separately, either in the same request or in different ones.

        Parameters
        ----------
        agrirouter_tenant_id : str
            The farmer's tenant ID in relation to which communication is done.

        confirmations : typing.Sequence[MessageConfirmation]
            List of message confirmations.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, MessageConfirmation

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.confirm_messages(
                agrirouter_tenant_id="x-agrirouter-tenant-id",
                confirmations=[
                    MessageConfirmation(
                        message_id="message_id",
                        endpoint_id="endpoint_id",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.confirm_messages(
            agrirouter_tenant_id=agrirouter_tenant_id, confirmations=confirmations, request_options=request_options
        )
        return _response.data

    async def list_tenant_endpoints(
        self, tenant_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> EndpointsListResponse:
        """
        Returns the current list of endpoints in the tenant together with their
        capability information.

        For endpoints owned by the authorized application, this operation also
        returns route-derived maps describing which endpoints they can send to
        and receive from for each message type.

        This operation is tenant-scoped and is intended for inspecting or
        refreshing endpoint information for one already-known tenant. Use it
        for example if you cannot/do not want to persist information from the
        `ENDPOINT_LIST_CHANGED` event or if your frontend doesn't have access to that
        data.

        It is not intended as the primary application-start or global re-sync operation.
        For that purpose, use `GET /tenants`, which returns all currently
        authorized tenants together with their related endpoints.

        Parameters
        ----------
        tenant_id : str
            The farmer's tenant ID in relation to which this operation is performed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EndpointsListResponse
            Tenant endpoints successfully retrieved

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.list_tenant_endpoints(
                tenant_id="tenantId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_tenant_endpoints(tenant_id, request_options=request_options)
        return _response.data

    async def list_authorized_tenants(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TenantsListResponse:
        """
        Returns all tenants for which the current application has an existing
        authorization together with the related endpoints known for each tenant.

        This operation is intended as the primary global synchronization
        endpoint, for example when an application starts, recovers after a
        crash, or otherwise needs to rebuild its complete tenant state.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TenantsListResponse
            Authorized tenants successfully retrieved

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.list_authorized_tenants()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_authorized_tenants(request_options=request_options)
        return _response.data

    async def list_compatible_applications(
        self, *, initiating_application_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> CompatibleApplicationsResponse:
        """
        Returns the catalog of applications whose declared capabilities are
        compatible with the application that would initiate the connection,
        i.e. messages could flow between them in at least one direction.
        Compatibility is computed from declared capabilities, so the result
        is available before any endpoint exists for the source.

        Parameters
        ----------
        initiating_application_id : str
            The initiating application to find compatible applications for.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CompatibleApplicationsResponse
            Compatible applications successfully retrieved

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.list_compatible_applications(
                initiating_application_id="initiating_application_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_compatible_applications(
            initiating_application_id=initiating_application_id, request_options=request_options
        )
        return _response.data

    async def put_endpoint(
        self,
        external_id: str,
        *,
        agrirouter_tenant_id: str,
        application_id: str,
        software_version_id: str,
        capabilities: typing.Sequence[EndpointCapability],
        subscriptions: typing.Sequence[EndpointSubscription],
        endpoint_type: EndpointTypeToCreate,
        name: typing.Optional[str] = OMIT,
        allow_delete_by_user: typing.Optional[bool] = OMIT,
        connections_uri: typing.Optional[str] = OMIT,
        owner_endpoint_external_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Endpoint:
        """
        This resource could be used to create new endpoint or reconfigure existing one.

        Parameters
        ----------
        external_id : str
            Application-defined external ID of the endpoint. SHOULD be formatted as a
            URN as defined by RFC 8141 (e.g. `urn:my-app:endpoint:42`). The `urn:`
            prefix itself is optional for backwards compatibility, but the value must
            always contain a namespace identifier and a namespace-specific string
            separated by a colon. The URN namespace identifier and namespace-specific
            string allow applications to scope their endpoint IDs in a stable,
            globally unique way.

        agrirouter_tenant_id : str
            The farmer's tenant ID in relation to which communication is done.

        application_id : str
            The ID of the application that owns the endpoint

        software_version_id : str
            The ID of the software version that owns the endpoint

        capabilities : typing.Sequence[EndpointCapability]
            The effective capabilities of the endpoint, must be subset of the capabilities of software version.

        subscriptions : typing.Sequence[EndpointSubscription]

        endpoint_type : EndpointTypeToCreate

        name : typing.Optional[str]
            Optional name of the endpoint, for easier identification in agrirouter web interface.
            Does not have to be unique.
            If not specified, the name would be generated automatically.

            When provided, must be 1-200 characters long and may contain letters from any
            script, digits, spaces, and the following special characters: `-`, `_`, `.`, `,`, `:`, `@`.
            Names consisting only of whitespace are not allowed as well, which is not
            expressed in the regex pattern.

            It is not guaranteed that this "application-set" name would be used,
            because user may override it with "user-set" name in agrirouter web interface.
            Name send via this API cannot override "user-set" name, but
            it can update "application-set" name at any time and user can choose to
            switch name back to "application-set".

        allow_delete_by_user : typing.Optional[bool]
            Flag indicating whether the user is allowed to delete this endpoint.
            Note that even when this flag is not set, the user can still force deletion of the endpoint. Applications must handle the ENDPOINT_DELETED event on a best-effort basis. It is also possible that an endpoint is deleted immediately after creation due to a race with the user disconnecting the entire application, so applications should not rely on this flag to prevent endpoint deletion entirely.

        connections_uri : typing.Optional[str]
            URI pointing to where the user can manage the entity connected to this endpoint, e.g. to disconnect or delete equipment from an equipment vendor. When provided, this URI will be shown when the user attempts to delete the endpoint, instead of the usual deletion dialog, directing them to the vendor's management page.

        owner_endpoint_external_id : typing.Optional[str]
            Optional external ID of the endpoint that should own (be the parent of) this endpoint. The referenced owner endpoint must belong to the same tenant and the same application as this endpoint, otherwise the request is rejected.
            When the owner endpoint is deleted, the endpoints it owns are deleted as well.
            Note that the owner endpoint must already be processed internally. Since endpoint state is propagated asynchronously, an owner endpoint that was just created may not yet be resolvable

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Endpoint
            Endpoint was successfully updated

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            EndpointCapability,
            EndpointCapabilityDirection,
            EndpointSubscription,
            EndpointTypeToCreate,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.put_endpoint(
                external_id="externalId",
                agrirouter_tenant_id="x-agrirouter-tenant-id",
                application_id="application_id",
                software_version_id="software_version_id",
                capabilities=[
                    EndpointCapability(
                        message_type="iso:11783:-10:taskdata:zip",
                        direction=EndpointCapabilityDirection.SEND,
                    )
                ],
                subscriptions=[
                    EndpointSubscription(
                        message_type="iso:11783:-10:taskdata:zip",
                    )
                ],
                endpoint_type=EndpointTypeToCreate.CLOUD_SOFTWARE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_endpoint(
            external_id,
            agrirouter_tenant_id=agrirouter_tenant_id,
            application_id=application_id,
            software_version_id=software_version_id,
            capabilities=capabilities,
            subscriptions=subscriptions,
            endpoint_type=endpoint_type,
            name=name,
            allow_delete_by_user=allow_delete_by_user,
            connections_uri=connections_uri,
            owner_endpoint_external_id=owner_endpoint_external_id,
            request_options=request_options,
        )
        return _response.data

    async def delete_endpoint(
        self, external_id: str, *, agrirouter_tenant_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete endpoint by external ID. This would remove the endpoint from agrirouter and it would no longer receive messages.

        Parameters
        ----------
        external_id : str
            Application-defined external ID of the endpoint. SHOULD be formatted as a
            URN as defined by RFC 8141 (e.g. `urn:my-app:endpoint:42`). The `urn:`
            prefix itself is optional for backwards compatibility, but the value must
            always contain a namespace identifier and a namespace-specific string
            separated by a colon. The URN namespace identifier and namespace-specific
            string allow applications to scope their endpoint IDs in a stable,
            globally unique way.

        agrirouter_tenant_id : str
            The farmer's tenant ID in relation to which communication is done.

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
            await client.delete_endpoint(
                external_id="externalId",
                agrirouter_tenant_id="x-agrirouter-tenant-id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_endpoint(
            external_id, agrirouter_tenant_id=agrirouter_tenant_id, request_options=request_options
        )
        return _response.data


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
