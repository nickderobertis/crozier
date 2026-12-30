

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .environment import FernApiEnvironment
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.spec_apply_request_spec import SpecApplyRequestSpec
from .types.spec_apply_response import SpecApplyResponse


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

    def on_run_apply_apply_policies_on_run_apply_post(
        self,
        *,
        user: str,
        project: str,
        spec: SpecApplyRequestSpec,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SpecApplyResponse:
        """
        Parameters
        ----------
        user : str
            The name of the user making the apply request

        project : str
            The name of the project the request is for

        spec : SpecApplyRequestSpec
            The spec to be applied

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpecApplyResponse
            Successful Response

        Examples
        --------
        from fern import (
            FernApi,
            RunSpecRequest,
            RunSpecRequestConfiguration_DevEnvironment,
        )

        client = FernApi()
        client.on_run_apply_apply_policies_on_run_apply_post(
            user="user",
            project="project",
            spec=RunSpecRequest(
                configuration=RunSpecRequestConfiguration_DevEnvironment(),
            ),
        )
        """
        _response = self._raw_client.on_run_apply_apply_policies_on_run_apply_post(
            user=user, project=project, spec=spec, request_options=request_options
        )
        return _response.data

    def on_fleet_apply_apply_policies_on_fleet_apply_post(
        self,
        *,
        user: str,
        project: str,
        spec: SpecApplyRequestSpec,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SpecApplyResponse:
        """
        Parameters
        ----------
        user : str
            The name of the user making the apply request

        project : str
            The name of the project the request is for

        spec : SpecApplyRequestSpec
            The spec to be applied

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpecApplyResponse
            Successful Response

        Examples
        --------
        from fern import (
            FernApi,
            RunSpecRequest,
            RunSpecRequestConfiguration_DevEnvironment,
        )

        client = FernApi()
        client.on_fleet_apply_apply_policies_on_fleet_apply_post(
            user="user",
            project="project",
            spec=RunSpecRequest(
                configuration=RunSpecRequestConfiguration_DevEnvironment(),
            ),
        )
        """
        _response = self._raw_client.on_fleet_apply_apply_policies_on_fleet_apply_post(
            user=user, project=project, spec=spec, request_options=request_options
        )
        return _response.data

    def on_volume_apply_apply_policies_on_volume_apply_post(
        self,
        *,
        user: str,
        project: str,
        spec: SpecApplyRequestSpec,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SpecApplyResponse:
        """
        Parameters
        ----------
        user : str
            The name of the user making the apply request

        project : str
            The name of the project the request is for

        spec : SpecApplyRequestSpec
            The spec to be applied

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpecApplyResponse
            Successful Response

        Examples
        --------
        from fern import (
            FernApi,
            RunSpecRequest,
            RunSpecRequestConfiguration_DevEnvironment,
        )

        client = FernApi()
        client.on_volume_apply_apply_policies_on_volume_apply_post(
            user="user",
            project="project",
            spec=RunSpecRequest(
                configuration=RunSpecRequestConfiguration_DevEnvironment(),
            ),
        )
        """
        _response = self._raw_client.on_volume_apply_apply_policies_on_volume_apply_post(
            user=user, project=project, spec=spec, request_options=request_options
        )
        return _response.data

    def on_gateway_apply_apply_policies_on_gateway_apply_post(
        self,
        *,
        user: str,
        project: str,
        spec: SpecApplyRequestSpec,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SpecApplyResponse:
        """
        Parameters
        ----------
        user : str
            The name of the user making the apply request

        project : str
            The name of the project the request is for

        spec : SpecApplyRequestSpec
            The spec to be applied

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpecApplyResponse
            Successful Response

        Examples
        --------
        from fern import (
            FernApi,
            RunSpecRequest,
            RunSpecRequestConfiguration_DevEnvironment,
        )

        client = FernApi()
        client.on_gateway_apply_apply_policies_on_gateway_apply_post(
            user="user",
            project="project",
            spec=RunSpecRequest(
                configuration=RunSpecRequestConfiguration_DevEnvironment(),
            ),
        )
        """
        _response = self._raw_client.on_gateway_apply_apply_policies_on_gateway_apply_post(
            user=user, project=project, spec=spec, request_options=request_options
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

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def on_run_apply_apply_policies_on_run_apply_post(
        self,
        *,
        user: str,
        project: str,
        spec: SpecApplyRequestSpec,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SpecApplyResponse:
        """
        Parameters
        ----------
        user : str
            The name of the user making the apply request

        project : str
            The name of the project the request is for

        spec : SpecApplyRequestSpec
            The spec to be applied

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpecApplyResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            RunSpecRequest,
            RunSpecRequestConfiguration_DevEnvironment,
        )

        client = AsyncFernApi()


        async def main() -> None:
            await client.on_run_apply_apply_policies_on_run_apply_post(
                user="user",
                project="project",
                spec=RunSpecRequest(
                    configuration=RunSpecRequestConfiguration_DevEnvironment(),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.on_run_apply_apply_policies_on_run_apply_post(
            user=user, project=project, spec=spec, request_options=request_options
        )
        return _response.data

    async def on_fleet_apply_apply_policies_on_fleet_apply_post(
        self,
        *,
        user: str,
        project: str,
        spec: SpecApplyRequestSpec,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SpecApplyResponse:
        """
        Parameters
        ----------
        user : str
            The name of the user making the apply request

        project : str
            The name of the project the request is for

        spec : SpecApplyRequestSpec
            The spec to be applied

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpecApplyResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            RunSpecRequest,
            RunSpecRequestConfiguration_DevEnvironment,
        )

        client = AsyncFernApi()


        async def main() -> None:
            await client.on_fleet_apply_apply_policies_on_fleet_apply_post(
                user="user",
                project="project",
                spec=RunSpecRequest(
                    configuration=RunSpecRequestConfiguration_DevEnvironment(),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.on_fleet_apply_apply_policies_on_fleet_apply_post(
            user=user, project=project, spec=spec, request_options=request_options
        )
        return _response.data

    async def on_volume_apply_apply_policies_on_volume_apply_post(
        self,
        *,
        user: str,
        project: str,
        spec: SpecApplyRequestSpec,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SpecApplyResponse:
        """
        Parameters
        ----------
        user : str
            The name of the user making the apply request

        project : str
            The name of the project the request is for

        spec : SpecApplyRequestSpec
            The spec to be applied

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpecApplyResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            RunSpecRequest,
            RunSpecRequestConfiguration_DevEnvironment,
        )

        client = AsyncFernApi()


        async def main() -> None:
            await client.on_volume_apply_apply_policies_on_volume_apply_post(
                user="user",
                project="project",
                spec=RunSpecRequest(
                    configuration=RunSpecRequestConfiguration_DevEnvironment(),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.on_volume_apply_apply_policies_on_volume_apply_post(
            user=user, project=project, spec=spec, request_options=request_options
        )
        return _response.data

    async def on_gateway_apply_apply_policies_on_gateway_apply_post(
        self,
        *,
        user: str,
        project: str,
        spec: SpecApplyRequestSpec,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SpecApplyResponse:
        """
        Parameters
        ----------
        user : str
            The name of the user making the apply request

        project : str
            The name of the project the request is for

        spec : SpecApplyRequestSpec
            The spec to be applied

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SpecApplyResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            RunSpecRequest,
            RunSpecRequestConfiguration_DevEnvironment,
        )

        client = AsyncFernApi()


        async def main() -> None:
            await client.on_gateway_apply_apply_policies_on_gateway_apply_post(
                user="user",
                project="project",
                spec=RunSpecRequest(
                    configuration=RunSpecRequestConfiguration_DevEnvironment(),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.on_gateway_apply_apply_policies_on_gateway_apply_post(
            user=user, project=project, spec=spec, request_options=request_options
        )
        return _response.data


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
