

import datetime as dt
import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .environment import FernApiEnvironment
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.capability_contract_view import CapabilityContractView
from .types.capability_version_policy import CapabilityVersionPolicy
from .types.capability_version_policy_allowed_versions_item import CapabilityVersionPolicyAllowedVersionsItem
from .types.capability_version_policy_default_strategy import CapabilityVersionPolicyDefaultStrategy
from .types.capability_version_policy_deprecation_policy import CapabilityVersionPolicyDeprecationPolicy
from .types.error_taxonomy_entry import ErrorTaxonomyEntry
from .types.io_schema_descriptor import IoSchemaDescriptor
from .types.lifecycle_state import LifecycleState
from .types.list_capabilities_response import ListCapabilitiesResponse
from .types.list_transport_profiles_response import ListTransportProfilesResponse
from .types.transport_kind import TransportKind
from .types.transport_profile import TransportProfile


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

    def list_capabilities(
        self,
        *,
        capability_key: typing.Optional[str] = None,
        tenant_id: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        lifecycle_state: typing.Optional[LifecycleState] = None,
        transport: typing.Optional[TransportKind] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListCapabilitiesResponse:
        """
        按能力、版本、状态、协议等条件过滤契约。

        Parameters
        ----------
        capability_key : typing.Optional[str]
            能力命名（点分）

        tenant_id : typing.Optional[str]

        version : typing.Optional[str]

        lifecycle_state : typing.Optional[LifecycleState]

        transport : typing.Optional[TransportKind]
            过滤包含指定传输协议的契约。

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListCapabilitiesResponse
            契约列表

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.list_capabilities(
            version="1.2.0",
        )
        """
        _response = self._raw_client.list_capabilities(
            capability_key=capability_key,
            tenant_id=tenant_id,
            version=version,
            lifecycle_state=lifecycle_state,
            transport=transport,
            request_options=request_options,
        )
        return _response.data

    def create_capability_contract(
        self,
        *,
        capability_key: str,
        version: str,
        provider_id: str,
        display_name: str,
        security_scope: str,
        io_schemas: typing.Sequence[IoSchemaDescriptor],
        transport_profiles: typing.Sequence[TransportProfile],
        tenant_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        tool_grant_required: typing.Optional[bool] = OMIT,
        error_taxonomy: typing.Optional[typing.Sequence[ErrorTaxonomyEntry]] = OMIT,
        observability_config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CapabilityContractView:
        """
        创建新的契约版本，默认状态为 draft。

        Parameters
        ----------
        capability_key : str

        version : str

        provider_id : str

        display_name : str

        security_scope : str

        io_schemas : typing.Sequence[IoSchemaDescriptor]

        transport_profiles : typing.Sequence[TransportProfile]

        tenant_id : typing.Optional[str]

        description : typing.Optional[str]

        tool_grant_required : typing.Optional[bool]

        error_taxonomy : typing.Optional[typing.Sequence[ErrorTaxonomyEntry]]

        observability_config : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CapabilityContractView
            创建成功

        Examples
        --------
        from fern import (
            FernApi,
            IoSchemaDescriptor,
            IoSchemaDescriptorDirection,
            IoSchemaDescriptorFormat,
            TransportKind,
            TransportProfile,
            TransportProfileMode,
            TransportProfileRetry,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.create_capability_contract(
            capability_key="capability_key",
            version="1.0.0",
            provider_id="provider_id",
            display_name="display_name",
            security_scope="security_scope",
            io_schemas=[
                IoSchemaDescriptor(
                    direction=IoSchemaDescriptorDirection.INPUT,
                    format=IoSchemaDescriptorFormat.JSON_SCHEMA,
                    schema_uri="schema_uri",
                )
            ],
            transport_profiles=[
                TransportProfile(
                    transport=TransportKind.HTTP,
                    mode=TransportProfileMode.PREFER,
                    timeout_ms=1,
                    retry=TransportProfileRetry(
                        max_attempts=1,
                    ),
                )
            ],
        )
        """
        _response = self._raw_client.create_capability_contract(
            capability_key=capability_key,
            version=version,
            provider_id=provider_id,
            display_name=display_name,
            security_scope=security_scope,
            io_schemas=io_schemas,
            transport_profiles=transport_profiles,
            tenant_id=tenant_id,
            description=description,
            tool_grant_required=tool_grant_required,
            error_taxonomy=error_taxonomy,
            observability_config=observability_config,
            request_options=request_options,
        )
        return _response.data

    def get_capability_contract(
        self,
        capability_key: str,
        version: str,
        *,
        tenant_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CapabilityContractView:
        """
        Parameters
        ----------
        capability_key : str

        version : str

        tenant_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CapabilityContractView
            契约信息

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.get_capability_contract(
            capability_key="capabilityKey",
            version="1.2.0",
        )
        """
        _response = self._raw_client.get_capability_contract(
            capability_key, version, tenant_id=tenant_id, request_options=request_options
        )
        return _response.data

    def update_capability_contract(
        self,
        capability_key_: str,
        version_: str,
        *,
        capability_key: str,
        version: str,
        provider_id: str,
        display_name: str,
        security_scope: str,
        io_schemas: typing.Sequence[IoSchemaDescriptor],
        transport_profiles: typing.Sequence[TransportProfile],
        tenant_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        tool_grant_required: typing.Optional[bool] = OMIT,
        error_taxonomy: typing.Optional[typing.Sequence[ErrorTaxonomyEntry]] = OMIT,
        observability_config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CapabilityContractView:
        """
        仅允许在 draft 状态更新；若需回滚，需使用回滚接口。

        Parameters
        ----------
        capability_key_ : str

        version_ : str

        capability_key : str

        version : str

        provider_id : str

        display_name : str

        security_scope : str

        io_schemas : typing.Sequence[IoSchemaDescriptor]

        transport_profiles : typing.Sequence[TransportProfile]

        tenant_id : typing.Optional[str]

        description : typing.Optional[str]

        tool_grant_required : typing.Optional[bool]

        error_taxonomy : typing.Optional[typing.Sequence[ErrorTaxonomyEntry]]

        observability_config : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CapabilityContractView
            更新成功

        Examples
        --------
        from fern import (
            FernApi,
            IoSchemaDescriptor,
            IoSchemaDescriptorDirection,
            IoSchemaDescriptorFormat,
            TransportKind,
            TransportProfile,
            TransportProfileMode,
            TransportProfileRetry,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.update_capability_contract(
            capability_key_="capabilityKey",
            version_="1.2.0",
            capability_key="capability_key",
            version="1.0.0",
            provider_id="provider_id",
            display_name="display_name",
            security_scope="security_scope",
            io_schemas=[
                IoSchemaDescriptor(
                    direction=IoSchemaDescriptorDirection.INPUT,
                    format=IoSchemaDescriptorFormat.JSON_SCHEMA,
                    schema_uri="schema_uri",
                )
            ],
            transport_profiles=[
                TransportProfile(
                    transport=TransportKind.HTTP,
                    mode=TransportProfileMode.PREFER,
                    timeout_ms=1,
                    retry=TransportProfileRetry(
                        max_attempts=1,
                    ),
                )
            ],
        )
        """
        _response = self._raw_client.update_capability_contract(
            capability_key_,
            version_,
            capability_key=capability_key,
            version=version,
            provider_id=provider_id,
            display_name=display_name,
            security_scope=security_scope,
            io_schemas=io_schemas,
            transport_profiles=transport_profiles,
            tenant_id=tenant_id,
            description=description,
            tool_grant_required=tool_grant_required,
            error_taxonomy=error_taxonomy,
            observability_config=observability_config,
            request_options=request_options,
        )
        return _response.data

    def publish_capability_contract(
        self,
        capability_key: str,
        version: str,
        *,
        effective_at: dt.datetime,
        notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        触发 Schema 校验、Scope/Tool Grant 校验、兼容性检查。成功后状态转为 published。

        Parameters
        ----------
        capability_key : str

        version : str

        effective_at : dt.datetime

        notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.publish_capability_contract(
            capability_key="capabilityKey",
            version="1.2.0",
            effective_at=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
        )
        """
        _response = self._raw_client.publish_capability_contract(
            capability_key, version, effective_at=effective_at, notes=notes, request_options=request_options
        )
        return _response.data

    def deprecate_capability_contract(
        self,
        capability_key: str,
        version: str,
        *,
        deprecated_at: dt.datetime,
        replacement_capability: typing.Optional[str] = OMIT,
        advisory_message: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        设置契约为 deprecated 并触发 EventBus 告警。

        Parameters
        ----------
        capability_key : str

        version : str

        deprecated_at : dt.datetime

        replacement_capability : typing.Optional[str]

        advisory_message : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.deprecate_capability_contract(
            capability_key="capabilityKey",
            version="1.2.0",
            deprecated_at=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
        )
        """
        _response = self._raw_client.deprecate_capability_contract(
            capability_key,
            version,
            deprecated_at=deprecated_at,
            replacement_capability=replacement_capability,
            advisory_message=advisory_message,
            request_options=request_options,
        )
        return _response.data

    def list_transport_profiles(
        self, capability_key: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListTransportProfilesResponse:
        """
        Parameters
        ----------
        capability_key : str

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListTransportProfilesResponse
            传输配置列表

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.list_transport_profiles(
            capability_key="capabilityKey",
            version="1.2.0",
        )
        """
        _response = self._raw_client.list_transport_profiles(capability_key, version, request_options=request_options)
        return _response.data

    def get_version_policy(
        self, capability_key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CapabilityVersionPolicy:
        """
        Parameters
        ----------
        capability_key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CapabilityVersionPolicy
            版本策略

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.get_version_policy(
            capability_key="capabilityKey",
        )
        """
        _response = self._raw_client.get_version_policy(capability_key, request_options=request_options)
        return _response.data

    def upsert_version_policy(
        self,
        capability_key_: str,
        *,
        capability_key: str,
        default_strategy: CapabilityVersionPolicyDefaultStrategy,
        allowed_versions: typing.Optional[typing.Sequence[CapabilityVersionPolicyAllowedVersionsItem]] = OMIT,
        compatibility_matrix: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        deprecation_policy: typing.Optional[CapabilityVersionPolicyDeprecationPolicy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        capability_key_ : str

        capability_key : str

        default_strategy : CapabilityVersionPolicyDefaultStrategy

        allowed_versions : typing.Optional[typing.Sequence[CapabilityVersionPolicyAllowedVersionsItem]]

        compatibility_matrix : typing.Optional[typing.Dict[str, typing.Any]]

        deprecation_policy : typing.Optional[CapabilityVersionPolicyDeprecationPolicy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import CapabilityVersionPolicyDefaultStrategy, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.upsert_version_policy(
            capability_key_="capabilityKey",
            capability_key="capability_key",
            default_strategy=CapabilityVersionPolicyDefaultStrategy.LATEST_MINOR,
        )
        """
        _response = self._raw_client.upsert_version_policy(
            capability_key_,
            capability_key=capability_key,
            default_strategy=default_strategy,
            allowed_versions=allowed_versions,
            compatibility_matrix=compatibility_matrix,
            deprecation_policy=deprecation_policy,
            request_options=request_options,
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

    async def list_capabilities(
        self,
        *,
        capability_key: typing.Optional[str] = None,
        tenant_id: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        lifecycle_state: typing.Optional[LifecycleState] = None,
        transport: typing.Optional[TransportKind] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListCapabilitiesResponse:
        """
        按能力、版本、状态、协议等条件过滤契约。

        Parameters
        ----------
        capability_key : typing.Optional[str]
            能力命名（点分）

        tenant_id : typing.Optional[str]

        version : typing.Optional[str]

        lifecycle_state : typing.Optional[LifecycleState]

        transport : typing.Optional[TransportKind]
            过滤包含指定传输协议的契约。

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListCapabilitiesResponse
            契约列表

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.list_capabilities(
                version="1.2.0",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_capabilities(
            capability_key=capability_key,
            tenant_id=tenant_id,
            version=version,
            lifecycle_state=lifecycle_state,
            transport=transport,
            request_options=request_options,
        )
        return _response.data

    async def create_capability_contract(
        self,
        *,
        capability_key: str,
        version: str,
        provider_id: str,
        display_name: str,
        security_scope: str,
        io_schemas: typing.Sequence[IoSchemaDescriptor],
        transport_profiles: typing.Sequence[TransportProfile],
        tenant_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        tool_grant_required: typing.Optional[bool] = OMIT,
        error_taxonomy: typing.Optional[typing.Sequence[ErrorTaxonomyEntry]] = OMIT,
        observability_config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CapabilityContractView:
        """
        创建新的契约版本，默认状态为 draft。

        Parameters
        ----------
        capability_key : str

        version : str

        provider_id : str

        display_name : str

        security_scope : str

        io_schemas : typing.Sequence[IoSchemaDescriptor]

        transport_profiles : typing.Sequence[TransportProfile]

        tenant_id : typing.Optional[str]

        description : typing.Optional[str]

        tool_grant_required : typing.Optional[bool]

        error_taxonomy : typing.Optional[typing.Sequence[ErrorTaxonomyEntry]]

        observability_config : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CapabilityContractView
            创建成功

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            IoSchemaDescriptor,
            IoSchemaDescriptorDirection,
            IoSchemaDescriptorFormat,
            TransportKind,
            TransportProfile,
            TransportProfileMode,
            TransportProfileRetry,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.create_capability_contract(
                capability_key="capability_key",
                version="1.0.0",
                provider_id="provider_id",
                display_name="display_name",
                security_scope="security_scope",
                io_schemas=[
                    IoSchemaDescriptor(
                        direction=IoSchemaDescriptorDirection.INPUT,
                        format=IoSchemaDescriptorFormat.JSON_SCHEMA,
                        schema_uri="schema_uri",
                    )
                ],
                transport_profiles=[
                    TransportProfile(
                        transport=TransportKind.HTTP,
                        mode=TransportProfileMode.PREFER,
                        timeout_ms=1,
                        retry=TransportProfileRetry(
                            max_attempts=1,
                        ),
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_capability_contract(
            capability_key=capability_key,
            version=version,
            provider_id=provider_id,
            display_name=display_name,
            security_scope=security_scope,
            io_schemas=io_schemas,
            transport_profiles=transport_profiles,
            tenant_id=tenant_id,
            description=description,
            tool_grant_required=tool_grant_required,
            error_taxonomy=error_taxonomy,
            observability_config=observability_config,
            request_options=request_options,
        )
        return _response.data

    async def get_capability_contract(
        self,
        capability_key: str,
        version: str,
        *,
        tenant_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CapabilityContractView:
        """
        Parameters
        ----------
        capability_key : str

        version : str

        tenant_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CapabilityContractView
            契约信息

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.get_capability_contract(
                capability_key="capabilityKey",
                version="1.2.0",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_capability_contract(
            capability_key, version, tenant_id=tenant_id, request_options=request_options
        )
        return _response.data

    async def update_capability_contract(
        self,
        capability_key_: str,
        version_: str,
        *,
        capability_key: str,
        version: str,
        provider_id: str,
        display_name: str,
        security_scope: str,
        io_schemas: typing.Sequence[IoSchemaDescriptor],
        transport_profiles: typing.Sequence[TransportProfile],
        tenant_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        tool_grant_required: typing.Optional[bool] = OMIT,
        error_taxonomy: typing.Optional[typing.Sequence[ErrorTaxonomyEntry]] = OMIT,
        observability_config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CapabilityContractView:
        """
        仅允许在 draft 状态更新；若需回滚，需使用回滚接口。

        Parameters
        ----------
        capability_key_ : str

        version_ : str

        capability_key : str

        version : str

        provider_id : str

        display_name : str

        security_scope : str

        io_schemas : typing.Sequence[IoSchemaDescriptor]

        transport_profiles : typing.Sequence[TransportProfile]

        tenant_id : typing.Optional[str]

        description : typing.Optional[str]

        tool_grant_required : typing.Optional[bool]

        error_taxonomy : typing.Optional[typing.Sequence[ErrorTaxonomyEntry]]

        observability_config : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CapabilityContractView
            更新成功

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            IoSchemaDescriptor,
            IoSchemaDescriptorDirection,
            IoSchemaDescriptorFormat,
            TransportKind,
            TransportProfile,
            TransportProfileMode,
            TransportProfileRetry,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.update_capability_contract(
                capability_key_="capabilityKey",
                version_="1.2.0",
                capability_key="capability_key",
                version="1.0.0",
                provider_id="provider_id",
                display_name="display_name",
                security_scope="security_scope",
                io_schemas=[
                    IoSchemaDescriptor(
                        direction=IoSchemaDescriptorDirection.INPUT,
                        format=IoSchemaDescriptorFormat.JSON_SCHEMA,
                        schema_uri="schema_uri",
                    )
                ],
                transport_profiles=[
                    TransportProfile(
                        transport=TransportKind.HTTP,
                        mode=TransportProfileMode.PREFER,
                        timeout_ms=1,
                        retry=TransportProfileRetry(
                            max_attempts=1,
                        ),
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_capability_contract(
            capability_key_,
            version_,
            capability_key=capability_key,
            version=version,
            provider_id=provider_id,
            display_name=display_name,
            security_scope=security_scope,
            io_schemas=io_schemas,
            transport_profiles=transport_profiles,
            tenant_id=tenant_id,
            description=description,
            tool_grant_required=tool_grant_required,
            error_taxonomy=error_taxonomy,
            observability_config=observability_config,
            request_options=request_options,
        )
        return _response.data

    async def publish_capability_contract(
        self,
        capability_key: str,
        version: str,
        *,
        effective_at: dt.datetime,
        notes: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        触发 Schema 校验、Scope/Tool Grant 校验、兼容性检查。成功后状态转为 published。

        Parameters
        ----------
        capability_key : str

        version : str

        effective_at : dt.datetime

        notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.publish_capability_contract(
                capability_key="capabilityKey",
                version="1.2.0",
                effective_at=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.publish_capability_contract(
            capability_key, version, effective_at=effective_at, notes=notes, request_options=request_options
        )
        return _response.data

    async def deprecate_capability_contract(
        self,
        capability_key: str,
        version: str,
        *,
        deprecated_at: dt.datetime,
        replacement_capability: typing.Optional[str] = OMIT,
        advisory_message: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        设置契约为 deprecated 并触发 EventBus 告警。

        Parameters
        ----------
        capability_key : str

        version : str

        deprecated_at : dt.datetime

        replacement_capability : typing.Optional[str]

        advisory_message : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.deprecate_capability_contract(
                capability_key="capabilityKey",
                version="1.2.0",
                deprecated_at=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.deprecate_capability_contract(
            capability_key,
            version,
            deprecated_at=deprecated_at,
            replacement_capability=replacement_capability,
            advisory_message=advisory_message,
            request_options=request_options,
        )
        return _response.data

    async def list_transport_profiles(
        self, capability_key: str, version: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListTransportProfilesResponse:
        """
        Parameters
        ----------
        capability_key : str

        version : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListTransportProfilesResponse
            传输配置列表

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.list_transport_profiles(
                capability_key="capabilityKey",
                version="1.2.0",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_transport_profiles(
            capability_key, version, request_options=request_options
        )
        return _response.data

    async def get_version_policy(
        self, capability_key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CapabilityVersionPolicy:
        """
        Parameters
        ----------
        capability_key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CapabilityVersionPolicy
            版本策略

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.get_version_policy(
                capability_key="capabilityKey",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_version_policy(capability_key, request_options=request_options)
        return _response.data

    async def upsert_version_policy(
        self,
        capability_key_: str,
        *,
        capability_key: str,
        default_strategy: CapabilityVersionPolicyDefaultStrategy,
        allowed_versions: typing.Optional[typing.Sequence[CapabilityVersionPolicyAllowedVersionsItem]] = OMIT,
        compatibility_matrix: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        deprecation_policy: typing.Optional[CapabilityVersionPolicyDeprecationPolicy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        capability_key_ : str

        capability_key : str

        default_strategy : CapabilityVersionPolicyDefaultStrategy

        allowed_versions : typing.Optional[typing.Sequence[CapabilityVersionPolicyAllowedVersionsItem]]

        compatibility_matrix : typing.Optional[typing.Dict[str, typing.Any]]

        deprecation_policy : typing.Optional[CapabilityVersionPolicyDeprecationPolicy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CapabilityVersionPolicyDefaultStrategy

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.upsert_version_policy(
                capability_key_="capabilityKey",
                capability_key="capability_key",
                default_strategy=CapabilityVersionPolicyDefaultStrategy.LATEST_MINOR,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upsert_version_policy(
            capability_key_,
            capability_key=capability_key,
            default_strategy=default_strategy,
            allowed_versions=allowed_versions,
            compatibility_matrix=compatibility_matrix,
            deprecation_policy=deprecation_policy,
            request_options=request_options,
        )
        return _response.data


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
