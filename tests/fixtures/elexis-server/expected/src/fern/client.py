

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger

if typing.TYPE_CHECKING:
    from .entity_management.client import AsyncEntityManagementClient, EntityManagementClient
    from .instance_service_v1.client import AsyncInstanceServiceV1Client, InstanceServiceV1Client
    from .legacy.client import AsyncLegacyClient, LegacyClient
    from .locks_service_v1.client import AsyncLocksServiceV1Client, LocksServiceV1Client
    from .management.client import AsyncManagementClient, ManagementClient
    from .message_service_v1.client import AsyncMessageServiceV1Client, MessageServiceV1Client
    from .stock_service_v1.client import AsyncStockServiceV1Client, StockServiceV1Client
    from .task_service_v1.client import AsyncTaskServiceV1Client, TaskServiceV1Client
    from .user.client import AsyncUserClient, UserClient
    from .user_management.client import AsyncUserManagementClient, UserManagementClient
    from .virtual_filesystem_service_v1.client import (
        AsyncVirtualFilesystemServiceV1Client,
        VirtualFilesystemServiceV1Client,
    )


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

    token : typing.Optional[typing.Union[str, typing.Callable[[], str]]]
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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
        token: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,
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
            base_url=base_url,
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
        self._management: typing.Optional[ManagementClient] = None
        self._entity_management: typing.Optional[EntityManagementClient] = None
        self._user_management: typing.Optional[UserManagementClient] = None
        self._instance_service_v1: typing.Optional[InstanceServiceV1Client] = None
        self._locks_service_v1: typing.Optional[LocksServiceV1Client] = None
        self._message_service_v1: typing.Optional[MessageServiceV1Client] = None
        self._task_service_v1: typing.Optional[TaskServiceV1Client] = None
        self._stock_service_v1: typing.Optional[StockServiceV1Client] = None
        self._virtual_filesystem_service_v1: typing.Optional[VirtualFilesystemServiceV1Client] = None
        self._user: typing.Optional[UserClient] = None
        self._legacy: typing.Optional[LegacyClient] = None

    @property
    def management(self):
        if self._management is None:
            from .management.client import ManagementClient

            self._management = ManagementClient(client_wrapper=self._client_wrapper)
        return self._management

    @property
    def entity_management(self):
        if self._entity_management is None:
            from .entity_management.client import EntityManagementClient

            self._entity_management = EntityManagementClient(client_wrapper=self._client_wrapper)
        return self._entity_management

    @property
    def user_management(self):
        if self._user_management is None:
            from .user_management.client import UserManagementClient

            self._user_management = UserManagementClient(client_wrapper=self._client_wrapper)
        return self._user_management

    @property
    def instance_service_v1(self):
        if self._instance_service_v1 is None:
            from .instance_service_v1.client import InstanceServiceV1Client

            self._instance_service_v1 = InstanceServiceV1Client(client_wrapper=self._client_wrapper)
        return self._instance_service_v1

    @property
    def locks_service_v1(self):
        if self._locks_service_v1 is None:
            from .locks_service_v1.client import LocksServiceV1Client

            self._locks_service_v1 = LocksServiceV1Client(client_wrapper=self._client_wrapper)
        return self._locks_service_v1

    @property
    def message_service_v1(self):
        if self._message_service_v1 is None:
            from .message_service_v1.client import MessageServiceV1Client

            self._message_service_v1 = MessageServiceV1Client(client_wrapper=self._client_wrapper)
        return self._message_service_v1

    @property
    def task_service_v1(self):
        if self._task_service_v1 is None:
            from .task_service_v1.client import TaskServiceV1Client

            self._task_service_v1 = TaskServiceV1Client(client_wrapper=self._client_wrapper)
        return self._task_service_v1

    @property
    def stock_service_v1(self):
        if self._stock_service_v1 is None:
            from .stock_service_v1.client import StockServiceV1Client

            self._stock_service_v1 = StockServiceV1Client(client_wrapper=self._client_wrapper)
        return self._stock_service_v1

    @property
    def virtual_filesystem_service_v1(self):
        if self._virtual_filesystem_service_v1 is None:
            from .virtual_filesystem_service_v1.client import VirtualFilesystemServiceV1Client

            self._virtual_filesystem_service_v1 = VirtualFilesystemServiceV1Client(client_wrapper=self._client_wrapper)
        return self._virtual_filesystem_service_v1

    @property
    def user(self):
        if self._user is None:
            from .user.client import UserClient

            self._user = UserClient(client_wrapper=self._client_wrapper)
        return self._user

    @property
    def legacy(self):
        if self._legacy is None:
            from .legacy.client import LegacyClient

            self._legacy = LegacyClient(client_wrapper=self._client_wrapper)
        return self._legacy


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
    base_url : str
        The base url to use for requests from the client.

    token : typing.Optional[typing.Union[str, typing.Callable[[], str]]]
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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
        token: typing.Optional[typing.Union[str, typing.Callable[[], str]]] = None,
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
            base_url=base_url,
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
        self._management: typing.Optional[AsyncManagementClient] = None
        self._entity_management: typing.Optional[AsyncEntityManagementClient] = None
        self._user_management: typing.Optional[AsyncUserManagementClient] = None
        self._instance_service_v1: typing.Optional[AsyncInstanceServiceV1Client] = None
        self._locks_service_v1: typing.Optional[AsyncLocksServiceV1Client] = None
        self._message_service_v1: typing.Optional[AsyncMessageServiceV1Client] = None
        self._task_service_v1: typing.Optional[AsyncTaskServiceV1Client] = None
        self._stock_service_v1: typing.Optional[AsyncStockServiceV1Client] = None
        self._virtual_filesystem_service_v1: typing.Optional[AsyncVirtualFilesystemServiceV1Client] = None
        self._user: typing.Optional[AsyncUserClient] = None
        self._legacy: typing.Optional[AsyncLegacyClient] = None

    @property
    def management(self):
        if self._management is None:
            from .management.client import AsyncManagementClient

            self._management = AsyncManagementClient(client_wrapper=self._client_wrapper)
        return self._management

    @property
    def entity_management(self):
        if self._entity_management is None:
            from .entity_management.client import AsyncEntityManagementClient

            self._entity_management = AsyncEntityManagementClient(client_wrapper=self._client_wrapper)
        return self._entity_management

    @property
    def user_management(self):
        if self._user_management is None:
            from .user_management.client import AsyncUserManagementClient

            self._user_management = AsyncUserManagementClient(client_wrapper=self._client_wrapper)
        return self._user_management

    @property
    def instance_service_v1(self):
        if self._instance_service_v1 is None:
            from .instance_service_v1.client import AsyncInstanceServiceV1Client

            self._instance_service_v1 = AsyncInstanceServiceV1Client(client_wrapper=self._client_wrapper)
        return self._instance_service_v1

    @property
    def locks_service_v1(self):
        if self._locks_service_v1 is None:
            from .locks_service_v1.client import AsyncLocksServiceV1Client

            self._locks_service_v1 = AsyncLocksServiceV1Client(client_wrapper=self._client_wrapper)
        return self._locks_service_v1

    @property
    def message_service_v1(self):
        if self._message_service_v1 is None:
            from .message_service_v1.client import AsyncMessageServiceV1Client

            self._message_service_v1 = AsyncMessageServiceV1Client(client_wrapper=self._client_wrapper)
        return self._message_service_v1

    @property
    def task_service_v1(self):
        if self._task_service_v1 is None:
            from .task_service_v1.client import AsyncTaskServiceV1Client

            self._task_service_v1 = AsyncTaskServiceV1Client(client_wrapper=self._client_wrapper)
        return self._task_service_v1

    @property
    def stock_service_v1(self):
        if self._stock_service_v1 is None:
            from .stock_service_v1.client import AsyncStockServiceV1Client

            self._stock_service_v1 = AsyncStockServiceV1Client(client_wrapper=self._client_wrapper)
        return self._stock_service_v1

    @property
    def virtual_filesystem_service_v1(self):
        if self._virtual_filesystem_service_v1 is None:
            from .virtual_filesystem_service_v1.client import AsyncVirtualFilesystemServiceV1Client

            self._virtual_filesystem_service_v1 = AsyncVirtualFilesystemServiceV1Client(
                client_wrapper=self._client_wrapper
            )
        return self._virtual_filesystem_service_v1

    @property
    def user(self):
        if self._user is None:
            from .user.client import AsyncUserClient

            self._user = AsyncUserClient(client_wrapper=self._client_wrapper)
        return self._user

    @property
    def legacy(self):
        if self._legacy is None:
            from .legacy.client import AsyncLegacyClient

            self._legacy = AsyncLegacyClient(client_wrapper=self._client_wrapper)
        return self._legacy
