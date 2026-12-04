

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .application_management.client import ApplicationManagementClient, AsyncApplicationManagementClient
    from .fast_extension.client import AsyncFastExtensionClient, FastExtensionClient
    from .offbox_templatesets_management.client import (
        AsyncOffboxTemplatesetsManagementClient,
        OffboxTemplatesetsManagementClient,
    )
    from .task_tracking.client import AsyncTaskTrackingClient, TaskTrackingClient
    from .template_management.client import AsyncTemplateManagementClient, TemplateManagementClient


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
        self._application_management: typing.Optional[ApplicationManagementClient] = None
        self._template_management: typing.Optional[TemplateManagementClient] = None
        self._task_tracking: typing.Optional[TaskTrackingClient] = None
        self._fast_extension: typing.Optional[FastExtensionClient] = None
        self._offbox_templatesets_management: typing.Optional[OffboxTemplatesetsManagementClient] = None

    @property
    def application_management(self):
        if self._application_management is None:
            from .application_management.client import ApplicationManagementClient

            self._application_management = ApplicationManagementClient(client_wrapper=self._client_wrapper)
        return self._application_management

    @property
    def template_management(self):
        if self._template_management is None:
            from .template_management.client import TemplateManagementClient

            self._template_management = TemplateManagementClient(client_wrapper=self._client_wrapper)
        return self._template_management

    @property
    def task_tracking(self):
        if self._task_tracking is None:
            from .task_tracking.client import TaskTrackingClient

            self._task_tracking = TaskTrackingClient(client_wrapper=self._client_wrapper)
        return self._task_tracking

    @property
    def fast_extension(self):
        if self._fast_extension is None:
            from .fast_extension.client import FastExtensionClient

            self._fast_extension = FastExtensionClient(client_wrapper=self._client_wrapper)
        return self._fast_extension

    @property
    def offbox_templatesets_management(self):
        if self._offbox_templatesets_management is None:
            from .offbox_templatesets_management.client import OffboxTemplatesetsManagementClient

            self._offbox_templatesets_management = OffboxTemplatesetsManagementClient(
                client_wrapper=self._client_wrapper
            )
        return self._offbox_templatesets_management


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
        self._application_management: typing.Optional[AsyncApplicationManagementClient] = None
        self._template_management: typing.Optional[AsyncTemplateManagementClient] = None
        self._task_tracking: typing.Optional[AsyncTaskTrackingClient] = None
        self._fast_extension: typing.Optional[AsyncFastExtensionClient] = None
        self._offbox_templatesets_management: typing.Optional[AsyncOffboxTemplatesetsManagementClient] = None

    @property
    def application_management(self):
        if self._application_management is None:
            from .application_management.client import AsyncApplicationManagementClient

            self._application_management = AsyncApplicationManagementClient(client_wrapper=self._client_wrapper)
        return self._application_management

    @property
    def template_management(self):
        if self._template_management is None:
            from .template_management.client import AsyncTemplateManagementClient

            self._template_management = AsyncTemplateManagementClient(client_wrapper=self._client_wrapper)
        return self._template_management

    @property
    def task_tracking(self):
        if self._task_tracking is None:
            from .task_tracking.client import AsyncTaskTrackingClient

            self._task_tracking = AsyncTaskTrackingClient(client_wrapper=self._client_wrapper)
        return self._task_tracking

    @property
    def fast_extension(self):
        if self._fast_extension is None:
            from .fast_extension.client import AsyncFastExtensionClient

            self._fast_extension = AsyncFastExtensionClient(client_wrapper=self._client_wrapper)
        return self._fast_extension

    @property
    def offbox_templatesets_management(self):
        if self._offbox_templatesets_management is None:
            from .offbox_templatesets_management.client import AsyncOffboxTemplatesetsManagementClient

            self._offbox_templatesets_management = AsyncOffboxTemplatesetsManagementClient(
                client_wrapper=self._client_wrapper
            )
        return self._offbox_templatesets_management


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
