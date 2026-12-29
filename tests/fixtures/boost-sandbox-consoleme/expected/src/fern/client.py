

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .environment import FernApiEnvironment
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.arn_array import ArnArray
from .types.change_generator_model_array import ChangeGeneratorModelArray
from .types.post_generate_changes_response import PostGenerateChangesResponse
from .types.user_model import UserModel

if typing.TYPE_CHECKING:
    from .apps.client import AppsClient, AsyncAppsClient
    from .audit.client import AsyncAuditClient, AuditClient
    from .managed_policies.client import AsyncManagedPoliciesClient, ManagedPoliciesClient
    from .policies.client import AsyncPoliciesClient, PoliciesClient
    from .privileged.client import AsyncPrivilegedClient, PrivilegedClient
    from .requests.client import AsyncRequestsClient, RequestsClient
    from .roles.client import AsyncRolesClient, RolesClient
    from .service_control_policies.client import AsyncServiceControlPoliciesClient, ServiceControlPoliciesClient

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



    server : typing.Optional[str]
        Server URL variable for 'server'. Defaults to 'https://consoleme.example.com'.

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

    client = FernApi()
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        server: typing.Optional[str] = None,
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
        if server is not None:
            _server = server if server is not None else "https://consoleme.example.com"
            _environment_url_templates = {
                FernApiEnvironment.DEFAULT: "{server}/api/v2",
            }
            _url_template = _environment_url_templates.get(environment, "{server}/api/v2")
            if base_url is None:
                base_url = _url_template.format(server=_server)
        self._client_wrapper = SyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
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
        self._requests: typing.Optional[RequestsClient] = None
        self._privileged: typing.Optional[PrivilegedClient] = None
        self._managed_policies: typing.Optional[ManagedPoliciesClient] = None
        self._service_control_policies: typing.Optional[ServiceControlPoliciesClient] = None
        self._roles: typing.Optional[RolesClient] = None
        self._policies: typing.Optional[PoliciesClient] = None
        self._apps: typing.Optional[AppsClient] = None
        self._audit: typing.Optional[AuditClient] = None

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def get_templated_changes(
        self,
        *,
        request: typing.Sequence[ChangeGeneratorModelArray],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostGenerateChangesResponse:
        """
        Parameters
        ----------
        request : typing.Sequence[ChangeGeneratorModelArray]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostGenerateChangesResponse
            OK

        Examples
        --------
        from fern import (
            ChangeGeneratorModelArray,
            ChangeGeneratorModelGeneratorType,
            FernApi,
            S3ChangeGeneratorModel,
        )

        client = FernApi()
        client.get_templated_changes(
            request=[
                ChangeGeneratorModelArray(
                    changes=[
                        S3ChangeGeneratorModel(
                            generator_type=ChangeGeneratorModelGeneratorType.ADVANCED,
                            resource_arn="resource_arn",
                            action_groups=["action_groups"],
                            bucket_prefix="/awesome/prefix/*",
                        )
                    ],
                )
            ],
        )
        """
        _response = self._raw_client.get_templated_changes(request=request, request_options=request_options)
        return _response.data

    def get_resources(
        self,
        *,
        account_id: typing.Optional[str] = None,
        resource_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        account_id : typing.Optional[str]

        resource_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_resources(
            resource_type="sqs",
        )
        """
        _response = self._raw_client.get_resources(
            account_id=account_id, resource_type=resource_type, request_options=request_options
        )
        return _response.data

    def typeahead_for_all_known_resource_ar_ns(
        self,
        *,
        typeahead: typing.Optional[str] = None,
        account_id: typing.Optional[str] = None,
        resource_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArnArray:
        """
        Parameters
        ----------
        typeahead : typing.Optional[str]

        account_id : typing.Optional[str]

        resource_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArnArray
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.typeahead_for_all_known_resource_ar_ns(
            typeahead="con",
            resource_type="sqs",
        )
        """
        _response = self._raw_client.typeahead_for_all_known_resource_ar_ns(
            typeahead=typeahead, account_id=account_id, resource_type=resource_type, request_options=request_options
        )
        return _response.data

    def get_details_about_current_user(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserModel:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_details_about_current_user()
        """
        _response = self._raw_client.get_details_about_current_user(request_options=request_options)
        return _response.data

    @property
    def requests(self):
        if self._requests is None:
            from .requests.client import RequestsClient

            self._requests = RequestsClient(client_wrapper=self._client_wrapper)
        return self._requests

    @property
    def privileged(self):
        if self._privileged is None:
            from .privileged.client import PrivilegedClient

            self._privileged = PrivilegedClient(client_wrapper=self._client_wrapper)
        return self._privileged

    @property
    def managed_policies(self):
        if self._managed_policies is None:
            from .managed_policies.client import ManagedPoliciesClient

            self._managed_policies = ManagedPoliciesClient(client_wrapper=self._client_wrapper)
        return self._managed_policies

    @property
    def service_control_policies(self):
        if self._service_control_policies is None:
            from .service_control_policies.client import ServiceControlPoliciesClient

            self._service_control_policies = ServiceControlPoliciesClient(client_wrapper=self._client_wrapper)
        return self._service_control_policies

    @property
    def roles(self):
        if self._roles is None:
            from .roles.client import RolesClient

            self._roles = RolesClient(client_wrapper=self._client_wrapper)
        return self._roles

    @property
    def policies(self):
        if self._policies is None:
            from .policies.client import PoliciesClient

            self._policies = PoliciesClient(client_wrapper=self._client_wrapper)
        return self._policies

    @property
    def apps(self):
        if self._apps is None:
            from .apps.client import AppsClient

            self._apps = AppsClient(client_wrapper=self._client_wrapper)
        return self._apps

    @property
    def audit(self):
        if self._audit is None:
            from .audit.client import AuditClient

            self._audit = AuditClient(client_wrapper=self._client_wrapper)
        return self._audit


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



    server : typing.Optional[str]
        Server URL variable for 'server'. Defaults to 'https://consoleme.example.com'.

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

    httpx_client : typing.Optional[httpx.AsyncClient]
        The httpx client to use for making requests, a preconfigured client is used by default, however this is useful should you want to pass in any custom httpx configuration.

    logging : typing.Optional[typing.Union[LogConfig, Logger]]
        Configure logging for the SDK. Accepts a LogConfig dict with 'level' (debug/info/warn/error), 'logger' (custom logger implementation), and 'silent' (boolean, defaults to True) fields. You can also pass a pre-configured Logger instance.

    Examples
    --------
    from fern import AsyncFernApi

    client = AsyncFernApi()
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        server: typing.Optional[str] = None,
        headers: typing.Optional[typing.Dict[str, str]] = None,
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
        if server is not None:
            _server = server if server is not None else "https://consoleme.example.com"
            _environment_url_templates = {
                FernApiEnvironment.DEFAULT: "{server}/api/v2",
            }
            _url_template = _environment_url_templates.get(environment, "{server}/api/v2")
            if base_url is None:
                base_url = _url_template.format(server=_server)
        self._client_wrapper = AsyncClientWrapper(
            base_url=_get_base_url(base_url=base_url, environment=environment),
            headers=headers,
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
        self._requests: typing.Optional[AsyncRequestsClient] = None
        self._privileged: typing.Optional[AsyncPrivilegedClient] = None
        self._managed_policies: typing.Optional[AsyncManagedPoliciesClient] = None
        self._service_control_policies: typing.Optional[AsyncServiceControlPoliciesClient] = None
        self._roles: typing.Optional[AsyncRolesClient] = None
        self._policies: typing.Optional[AsyncPoliciesClient] = None
        self._apps: typing.Optional[AsyncAppsClient] = None
        self._audit: typing.Optional[AsyncAuditClient] = None

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def get_templated_changes(
        self,
        *,
        request: typing.Sequence[ChangeGeneratorModelArray],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostGenerateChangesResponse:
        """
        Parameters
        ----------
        request : typing.Sequence[ChangeGeneratorModelArray]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostGenerateChangesResponse
            OK

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            ChangeGeneratorModelArray,
            ChangeGeneratorModelGeneratorType,
            S3ChangeGeneratorModel,
        )

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_templated_changes(
                request=[
                    ChangeGeneratorModelArray(
                        changes=[
                            S3ChangeGeneratorModel(
                                generator_type=ChangeGeneratorModelGeneratorType.ADVANCED,
                                resource_arn="resource_arn",
                                action_groups=["action_groups"],
                                bucket_prefix="/awesome/prefix/*",
                            )
                        ],
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_templated_changes(request=request, request_options=request_options)
        return _response.data

    async def get_resources(
        self,
        *,
        account_id: typing.Optional[str] = None,
        resource_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        account_id : typing.Optional[str]

        resource_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_resources(
                resource_type="sqs",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_resources(
            account_id=account_id, resource_type=resource_type, request_options=request_options
        )
        return _response.data

    async def typeahead_for_all_known_resource_ar_ns(
        self,
        *,
        typeahead: typing.Optional[str] = None,
        account_id: typing.Optional[str] = None,
        resource_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ArnArray:
        """
        Parameters
        ----------
        typeahead : typing.Optional[str]

        account_id : typing.Optional[str]

        resource_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ArnArray
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.typeahead_for_all_known_resource_ar_ns(
                typeahead="con",
                resource_type="sqs",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.typeahead_for_all_known_resource_ar_ns(
            typeahead=typeahead, account_id=account_id, resource_type=resource_type, request_options=request_options
        )
        return _response.data

    async def get_details_about_current_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserModel:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_details_about_current_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_details_about_current_user(request_options=request_options)
        return _response.data

    @property
    def requests(self):
        if self._requests is None:
            from .requests.client import AsyncRequestsClient

            self._requests = AsyncRequestsClient(client_wrapper=self._client_wrapper)
        return self._requests

    @property
    def privileged(self):
        if self._privileged is None:
            from .privileged.client import AsyncPrivilegedClient

            self._privileged = AsyncPrivilegedClient(client_wrapper=self._client_wrapper)
        return self._privileged

    @property
    def managed_policies(self):
        if self._managed_policies is None:
            from .managed_policies.client import AsyncManagedPoliciesClient

            self._managed_policies = AsyncManagedPoliciesClient(client_wrapper=self._client_wrapper)
        return self._managed_policies

    @property
    def service_control_policies(self):
        if self._service_control_policies is None:
            from .service_control_policies.client import AsyncServiceControlPoliciesClient

            self._service_control_policies = AsyncServiceControlPoliciesClient(client_wrapper=self._client_wrapper)
        return self._service_control_policies

    @property
    def roles(self):
        if self._roles is None:
            from .roles.client import AsyncRolesClient

            self._roles = AsyncRolesClient(client_wrapper=self._client_wrapper)
        return self._roles

    @property
    def policies(self):
        if self._policies is None:
            from .policies.client import AsyncPoliciesClient

            self._policies = AsyncPoliciesClient(client_wrapper=self._client_wrapper)
        return self._policies

    @property
    def apps(self):
        if self._apps is None:
            from .apps.client import AsyncAppsClient

            self._apps = AsyncAppsClient(client_wrapper=self._client_wrapper)
        return self._apps

    @property
    def audit(self):
        if self._audit is None:
            from .audit.client import AsyncAuditClient

            self._audit = AsyncAuditClient(client_wrapper=self._client_wrapper)
        return self._audit


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
