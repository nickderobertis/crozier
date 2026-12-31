

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .blueprints.client import AsyncBlueprintsClient, BlueprintsClient
    from .export.client import AsyncExportClient, ExportClient
    from .import_.client import AsyncImportClient, ImportClient
    from .jobs.client import AsyncJobsClient, JobsClient
    from .manifests.client import AsyncManifestsClient, ManifestsClient
    from .marketplace_listing_versions.client import (
        AsyncMarketplaceListingVersionsClient,
        MarketplaceListingVersionsClient,
    )
    from .marketplace_listings.client import AsyncMarketplaceListingsClient, MarketplaceListingsClient
    from .patches.client import AsyncPatchesClient, PatchesClient
    from .uniqueness_criteria.client import AsyncUniquenessCriteriaClient, UniquenessCriteriaClient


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
        self._jobs: typing.Optional[JobsClient] = None
        self._export: typing.Optional[ExportClient] = None
        self._import_: typing.Optional[ImportClient] = None
        self._manifests: typing.Optional[ManifestsClient] = None
        self._blueprints: typing.Optional[BlueprintsClient] = None
        self._patches: typing.Optional[PatchesClient] = None
        self._marketplace_listings: typing.Optional[MarketplaceListingsClient] = None
        self._marketplace_listing_versions: typing.Optional[MarketplaceListingVersionsClient] = None
        self._uniqueness_criteria: typing.Optional[UniquenessCriteriaClient] = None

    @property
    def jobs(self):
        if self._jobs is None:
            from .jobs.client import JobsClient

            self._jobs = JobsClient(client_wrapper=self._client_wrapper)
        return self._jobs

    @property
    def export(self):
        if self._export is None:
            from .export.client import ExportClient

            self._export = ExportClient(client_wrapper=self._client_wrapper)
        return self._export

    @property
    def import_(self):
        if self._import_ is None:
            from .import_.client import ImportClient

            self._import_ = ImportClient(client_wrapper=self._client_wrapper)
        return self._import_

    @property
    def manifests(self):
        if self._manifests is None:
            from .manifests.client import ManifestsClient

            self._manifests = ManifestsClient(client_wrapper=self._client_wrapper)
        return self._manifests

    @property
    def blueprints(self):
        if self._blueprints is None:
            from .blueprints.client import BlueprintsClient

            self._blueprints = BlueprintsClient(client_wrapper=self._client_wrapper)
        return self._blueprints

    @property
    def patches(self):
        if self._patches is None:
            from .patches.client import PatchesClient

            self._patches = PatchesClient(client_wrapper=self._client_wrapper)
        return self._patches

    @property
    def marketplace_listings(self):
        if self._marketplace_listings is None:
            from .marketplace_listings.client import MarketplaceListingsClient

            self._marketplace_listings = MarketplaceListingsClient(client_wrapper=self._client_wrapper)
        return self._marketplace_listings

    @property
    def marketplace_listing_versions(self):
        if self._marketplace_listing_versions is None:
            from .marketplace_listing_versions.client import MarketplaceListingVersionsClient

            self._marketplace_listing_versions = MarketplaceListingVersionsClient(client_wrapper=self._client_wrapper)
        return self._marketplace_listing_versions

    @property
    def uniqueness_criteria(self):
        if self._uniqueness_criteria is None:
            from .uniqueness_criteria.client import UniquenessCriteriaClient

            self._uniqueness_criteria = UniquenessCriteriaClient(client_wrapper=self._client_wrapper)
        return self._uniqueness_criteria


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
        self._jobs: typing.Optional[AsyncJobsClient] = None
        self._export: typing.Optional[AsyncExportClient] = None
        self._import_: typing.Optional[AsyncImportClient] = None
        self._manifests: typing.Optional[AsyncManifestsClient] = None
        self._blueprints: typing.Optional[AsyncBlueprintsClient] = None
        self._patches: typing.Optional[AsyncPatchesClient] = None
        self._marketplace_listings: typing.Optional[AsyncMarketplaceListingsClient] = None
        self._marketplace_listing_versions: typing.Optional[AsyncMarketplaceListingVersionsClient] = None
        self._uniqueness_criteria: typing.Optional[AsyncUniquenessCriteriaClient] = None

    @property
    def jobs(self):
        if self._jobs is None:
            from .jobs.client import AsyncJobsClient

            self._jobs = AsyncJobsClient(client_wrapper=self._client_wrapper)
        return self._jobs

    @property
    def export(self):
        if self._export is None:
            from .export.client import AsyncExportClient

            self._export = AsyncExportClient(client_wrapper=self._client_wrapper)
        return self._export

    @property
    def import_(self):
        if self._import_ is None:
            from .import_.client import AsyncImportClient

            self._import_ = AsyncImportClient(client_wrapper=self._client_wrapper)
        return self._import_

    @property
    def manifests(self):
        if self._manifests is None:
            from .manifests.client import AsyncManifestsClient

            self._manifests = AsyncManifestsClient(client_wrapper=self._client_wrapper)
        return self._manifests

    @property
    def blueprints(self):
        if self._blueprints is None:
            from .blueprints.client import AsyncBlueprintsClient

            self._blueprints = AsyncBlueprintsClient(client_wrapper=self._client_wrapper)
        return self._blueprints

    @property
    def patches(self):
        if self._patches is None:
            from .patches.client import AsyncPatchesClient

            self._patches = AsyncPatchesClient(client_wrapper=self._client_wrapper)
        return self._patches

    @property
    def marketplace_listings(self):
        if self._marketplace_listings is None:
            from .marketplace_listings.client import AsyncMarketplaceListingsClient

            self._marketplace_listings = AsyncMarketplaceListingsClient(client_wrapper=self._client_wrapper)
        return self._marketplace_listings

    @property
    def marketplace_listing_versions(self):
        if self._marketplace_listing_versions is None:
            from .marketplace_listing_versions.client import AsyncMarketplaceListingVersionsClient

            self._marketplace_listing_versions = AsyncMarketplaceListingVersionsClient(
                client_wrapper=self._client_wrapper
            )
        return self._marketplace_listing_versions

    @property
    def uniqueness_criteria(self):
        if self._uniqueness_criteria is None:
            from .uniqueness_criteria.client import AsyncUniquenessCriteriaClient

            self._uniqueness_criteria = AsyncUniquenessCriteriaClient(client_wrapper=self._client_wrapper)
        return self._uniqueness_criteria


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
