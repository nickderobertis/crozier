

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger

if typing.TYPE_CHECKING:
    from .authenticationservice.client import AsyncAuthenticationserviceClient, AuthenticationserviceClient
    from .categoryservice.client import AsyncCategoryserviceClient, CategoryserviceClient
    from .commentservice.client import AsyncCommentserviceClient, CommentserviceClient
    from .filetransferservice.client import AsyncFiletransferserviceClient, FiletransferserviceClient
    from .interactionservice.client import AsyncInteractionserviceClient, InteractionserviceClient
    from .navigationservice.client import AsyncNavigationserviceClient, NavigationserviceClient
    from .pageservice.client import AsyncPageserviceClient, PageserviceClient
    from .postservice.client import AsyncPostserviceClient, PostserviceClient
    from .siteservice.client import AsyncSiteserviceClient, SiteserviceClient
    from .tagservice.client import AsyncTagserviceClient, TagserviceClient
    from .userprofileservice.client import AsyncUserprofileserviceClient, UserprofileserviceClient


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : str
        The base url to use for requests from the client.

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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
        self._categoryservice: typing.Optional[CategoryserviceClient] = None
        self._commentservice: typing.Optional[CommentserviceClient] = None
        self._filetransferservice: typing.Optional[FiletransferserviceClient] = None
        self._interactionservice: typing.Optional[InteractionserviceClient] = None
        self._authenticationservice: typing.Optional[AuthenticationserviceClient] = None
        self._userprofileservice: typing.Optional[UserprofileserviceClient] = None
        self._navigationservice: typing.Optional[NavigationserviceClient] = None
        self._pageservice: typing.Optional[PageserviceClient] = None
        self._postservice: typing.Optional[PostserviceClient] = None
        self._siteservice: typing.Optional[SiteserviceClient] = None
        self._tagservice: typing.Optional[TagserviceClient] = None

    @property
    def categoryservice(self):
        if self._categoryservice is None:
            from .categoryservice.client import CategoryserviceClient

            self._categoryservice = CategoryserviceClient(client_wrapper=self._client_wrapper)
        return self._categoryservice

    @property
    def commentservice(self):
        if self._commentservice is None:
            from .commentservice.client import CommentserviceClient

            self._commentservice = CommentserviceClient(client_wrapper=self._client_wrapper)
        return self._commentservice

    @property
    def filetransferservice(self):
        if self._filetransferservice is None:
            from .filetransferservice.client import FiletransferserviceClient

            self._filetransferservice = FiletransferserviceClient(client_wrapper=self._client_wrapper)
        return self._filetransferservice

    @property
    def interactionservice(self):
        if self._interactionservice is None:
            from .interactionservice.client import InteractionserviceClient

            self._interactionservice = InteractionserviceClient(client_wrapper=self._client_wrapper)
        return self._interactionservice

    @property
    def authenticationservice(self):
        if self._authenticationservice is None:
            from .authenticationservice.client import AuthenticationserviceClient

            self._authenticationservice = AuthenticationserviceClient(client_wrapper=self._client_wrapper)
        return self._authenticationservice

    @property
    def userprofileservice(self):
        if self._userprofileservice is None:
            from .userprofileservice.client import UserprofileserviceClient

            self._userprofileservice = UserprofileserviceClient(client_wrapper=self._client_wrapper)
        return self._userprofileservice

    @property
    def navigationservice(self):
        if self._navigationservice is None:
            from .navigationservice.client import NavigationserviceClient

            self._navigationservice = NavigationserviceClient(client_wrapper=self._client_wrapper)
        return self._navigationservice

    @property
    def pageservice(self):
        if self._pageservice is None:
            from .pageservice.client import PageserviceClient

            self._pageservice = PageserviceClient(client_wrapper=self._client_wrapper)
        return self._pageservice

    @property
    def postservice(self):
        if self._postservice is None:
            from .postservice.client import PostserviceClient

            self._postservice = PostserviceClient(client_wrapper=self._client_wrapper)
        return self._postservice

    @property
    def siteservice(self):
        if self._siteservice is None:
            from .siteservice.client import SiteserviceClient

            self._siteservice = SiteserviceClient(client_wrapper=self._client_wrapper)
        return self._siteservice

    @property
    def tagservice(self):
        if self._tagservice is None:
            from .tagservice.client import TagserviceClient

            self._tagservice = TagserviceClient(client_wrapper=self._client_wrapper)
        return self._tagservice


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
        base_url="https://yourhost.com/path/to/api",
    )
    """

    def __init__(
        self,
        *,
        base_url: str,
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
        self._categoryservice: typing.Optional[AsyncCategoryserviceClient] = None
        self._commentservice: typing.Optional[AsyncCommentserviceClient] = None
        self._filetransferservice: typing.Optional[AsyncFiletransferserviceClient] = None
        self._interactionservice: typing.Optional[AsyncInteractionserviceClient] = None
        self._authenticationservice: typing.Optional[AsyncAuthenticationserviceClient] = None
        self._userprofileservice: typing.Optional[AsyncUserprofileserviceClient] = None
        self._navigationservice: typing.Optional[AsyncNavigationserviceClient] = None
        self._pageservice: typing.Optional[AsyncPageserviceClient] = None
        self._postservice: typing.Optional[AsyncPostserviceClient] = None
        self._siteservice: typing.Optional[AsyncSiteserviceClient] = None
        self._tagservice: typing.Optional[AsyncTagserviceClient] = None

    @property
    def categoryservice(self):
        if self._categoryservice is None:
            from .categoryservice.client import AsyncCategoryserviceClient

            self._categoryservice = AsyncCategoryserviceClient(client_wrapper=self._client_wrapper)
        return self._categoryservice

    @property
    def commentservice(self):
        if self._commentservice is None:
            from .commentservice.client import AsyncCommentserviceClient

            self._commentservice = AsyncCommentserviceClient(client_wrapper=self._client_wrapper)
        return self._commentservice

    @property
    def filetransferservice(self):
        if self._filetransferservice is None:
            from .filetransferservice.client import AsyncFiletransferserviceClient

            self._filetransferservice = AsyncFiletransferserviceClient(client_wrapper=self._client_wrapper)
        return self._filetransferservice

    @property
    def interactionservice(self):
        if self._interactionservice is None:
            from .interactionservice.client import AsyncInteractionserviceClient

            self._interactionservice = AsyncInteractionserviceClient(client_wrapper=self._client_wrapper)
        return self._interactionservice

    @property
    def authenticationservice(self):
        if self._authenticationservice is None:
            from .authenticationservice.client import AsyncAuthenticationserviceClient

            self._authenticationservice = AsyncAuthenticationserviceClient(client_wrapper=self._client_wrapper)
        return self._authenticationservice

    @property
    def userprofileservice(self):
        if self._userprofileservice is None:
            from .userprofileservice.client import AsyncUserprofileserviceClient

            self._userprofileservice = AsyncUserprofileserviceClient(client_wrapper=self._client_wrapper)
        return self._userprofileservice

    @property
    def navigationservice(self):
        if self._navigationservice is None:
            from .navigationservice.client import AsyncNavigationserviceClient

            self._navigationservice = AsyncNavigationserviceClient(client_wrapper=self._client_wrapper)
        return self._navigationservice

    @property
    def pageservice(self):
        if self._pageservice is None:
            from .pageservice.client import AsyncPageserviceClient

            self._pageservice = AsyncPageserviceClient(client_wrapper=self._client_wrapper)
        return self._pageservice

    @property
    def postservice(self):
        if self._postservice is None:
            from .postservice.client import AsyncPostserviceClient

            self._postservice = AsyncPostserviceClient(client_wrapper=self._client_wrapper)
        return self._postservice

    @property
    def siteservice(self):
        if self._siteservice is None:
            from .siteservice.client import AsyncSiteserviceClient

            self._siteservice = AsyncSiteserviceClient(client_wrapper=self._client_wrapper)
        return self._siteservice

    @property
    def tagservice(self):
        if self._tagservice is None:
            from .tagservice.client import AsyncTagserviceClient

            self._tagservice = AsyncTagserviceClient(client_wrapper=self._client_wrapper)
        return self._tagservice
