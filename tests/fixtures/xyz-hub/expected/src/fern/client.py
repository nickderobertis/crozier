

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .manage_branches.client import AsyncManageBranchesClient, ManageBranchesClient
    from .manage_changesets.client import AsyncManageChangesetsClient, ManageChangesetsClient
    from .manage_connectors.client import AsyncManageConnectorsClient, ManageConnectorsClient
    from .manage_data_references.client import AsyncManageDataReferencesClient, ManageDataReferencesClient
    from .manage_spaces.client import AsyncManageSpacesClient, ManageSpacesClient
    from .manage_subscriptions.client import AsyncManageSubscriptionsClient, ManageSubscriptionsClient
    from .manage_tags.client import AsyncManageTagsClient, ManageTagsClient
    from .read_features.client import AsyncReadFeaturesClient, ReadFeaturesClient
    from .write_features.client import AsyncWriteFeaturesClient, WriteFeaturesClient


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
        self._manage_spaces: typing.Optional[ManageSpacesClient] = None
        self._manage_branches: typing.Optional[ManageBranchesClient] = None
        self._manage_changesets: typing.Optional[ManageChangesetsClient] = None
        self._manage_tags: typing.Optional[ManageTagsClient] = None
        self._read_features: typing.Optional[ReadFeaturesClient] = None
        self._write_features: typing.Optional[WriteFeaturesClient] = None
        self._manage_connectors: typing.Optional[ManageConnectorsClient] = None
        self._manage_subscriptions: typing.Optional[ManageSubscriptionsClient] = None
        self._manage_data_references: typing.Optional[ManageDataReferencesClient] = None

    @property
    def manage_spaces(self):
        if self._manage_spaces is None:
            from .manage_spaces.client import ManageSpacesClient

            self._manage_spaces = ManageSpacesClient(client_wrapper=self._client_wrapper)
        return self._manage_spaces

    @property
    def manage_branches(self):
        if self._manage_branches is None:
            from .manage_branches.client import ManageBranchesClient

            self._manage_branches = ManageBranchesClient(client_wrapper=self._client_wrapper)
        return self._manage_branches

    @property
    def manage_changesets(self):
        if self._manage_changesets is None:
            from .manage_changesets.client import ManageChangesetsClient

            self._manage_changesets = ManageChangesetsClient(client_wrapper=self._client_wrapper)
        return self._manage_changesets

    @property
    def manage_tags(self):
        if self._manage_tags is None:
            from .manage_tags.client import ManageTagsClient

            self._manage_tags = ManageTagsClient(client_wrapper=self._client_wrapper)
        return self._manage_tags

    @property
    def read_features(self):
        if self._read_features is None:
            from .read_features.client import ReadFeaturesClient

            self._read_features = ReadFeaturesClient(client_wrapper=self._client_wrapper)
        return self._read_features

    @property
    def write_features(self):
        if self._write_features is None:
            from .write_features.client import WriteFeaturesClient

            self._write_features = WriteFeaturesClient(client_wrapper=self._client_wrapper)
        return self._write_features

    @property
    def manage_connectors(self):
        if self._manage_connectors is None:
            from .manage_connectors.client import ManageConnectorsClient

            self._manage_connectors = ManageConnectorsClient(client_wrapper=self._client_wrapper)
        return self._manage_connectors

    @property
    def manage_subscriptions(self):
        if self._manage_subscriptions is None:
            from .manage_subscriptions.client import ManageSubscriptionsClient

            self._manage_subscriptions = ManageSubscriptionsClient(client_wrapper=self._client_wrapper)
        return self._manage_subscriptions

    @property
    def manage_data_references(self):
        if self._manage_data_references is None:
            from .manage_data_references.client import ManageDataReferencesClient

            self._manage_data_references = ManageDataReferencesClient(client_wrapper=self._client_wrapper)
        return self._manage_data_references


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
        self._manage_spaces: typing.Optional[AsyncManageSpacesClient] = None
        self._manage_branches: typing.Optional[AsyncManageBranchesClient] = None
        self._manage_changesets: typing.Optional[AsyncManageChangesetsClient] = None
        self._manage_tags: typing.Optional[AsyncManageTagsClient] = None
        self._read_features: typing.Optional[AsyncReadFeaturesClient] = None
        self._write_features: typing.Optional[AsyncWriteFeaturesClient] = None
        self._manage_connectors: typing.Optional[AsyncManageConnectorsClient] = None
        self._manage_subscriptions: typing.Optional[AsyncManageSubscriptionsClient] = None
        self._manage_data_references: typing.Optional[AsyncManageDataReferencesClient] = None

    @property
    def manage_spaces(self):
        if self._manage_spaces is None:
            from .manage_spaces.client import AsyncManageSpacesClient

            self._manage_spaces = AsyncManageSpacesClient(client_wrapper=self._client_wrapper)
        return self._manage_spaces

    @property
    def manage_branches(self):
        if self._manage_branches is None:
            from .manage_branches.client import AsyncManageBranchesClient

            self._manage_branches = AsyncManageBranchesClient(client_wrapper=self._client_wrapper)
        return self._manage_branches

    @property
    def manage_changesets(self):
        if self._manage_changesets is None:
            from .manage_changesets.client import AsyncManageChangesetsClient

            self._manage_changesets = AsyncManageChangesetsClient(client_wrapper=self._client_wrapper)
        return self._manage_changesets

    @property
    def manage_tags(self):
        if self._manage_tags is None:
            from .manage_tags.client import AsyncManageTagsClient

            self._manage_tags = AsyncManageTagsClient(client_wrapper=self._client_wrapper)
        return self._manage_tags

    @property
    def read_features(self):
        if self._read_features is None:
            from .read_features.client import AsyncReadFeaturesClient

            self._read_features = AsyncReadFeaturesClient(client_wrapper=self._client_wrapper)
        return self._read_features

    @property
    def write_features(self):
        if self._write_features is None:
            from .write_features.client import AsyncWriteFeaturesClient

            self._write_features = AsyncWriteFeaturesClient(client_wrapper=self._client_wrapper)
        return self._write_features

    @property
    def manage_connectors(self):
        if self._manage_connectors is None:
            from .manage_connectors.client import AsyncManageConnectorsClient

            self._manage_connectors = AsyncManageConnectorsClient(client_wrapper=self._client_wrapper)
        return self._manage_connectors

    @property
    def manage_subscriptions(self):
        if self._manage_subscriptions is None:
            from .manage_subscriptions.client import AsyncManageSubscriptionsClient

            self._manage_subscriptions = AsyncManageSubscriptionsClient(client_wrapper=self._client_wrapper)
        return self._manage_subscriptions

    @property
    def manage_data_references(self):
        if self._manage_data_references is None:
            from .manage_data_references.client import AsyncManageDataReferencesClient

            self._manage_data_references = AsyncManageDataReferencesClient(client_wrapper=self._client_wrapper)
        return self._manage_data_references


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
