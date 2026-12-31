

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .affiliates.client import AffiliatesClient, AsyncAffiliatesClient
    from .ai.client import AiClient, AsyncAiClient
    from .ambassador.client import AmbassadorClient, AsyncAmbassadorClient
    from .api_keys.client import ApiKeysClient, AsyncApiKeysClient
    from .ats.client import AsyncAtsClient, AtsClient
    from .authentication.client import AsyncAuthenticationClient, AuthenticationClient
    from .billing.client import AsyncBillingClient, BillingClient
    from .changelog.client import AsyncChangelogClient, ChangelogClient
    from .documents.client import AsyncDocumentsClient, DocumentsClient
    from .git_hub.client import AsyncGitHubClient, GitHubClient
    from .health.client import AsyncHealthClient, HealthClient
    from .portfolio_assets.client import AsyncPortfolioAssetsClient, PortfolioAssetsClient
    from .portfolios.client import AsyncPortfoliosClient, PortfoliosClient
    from .profile.client import AsyncProfileClient, ProfileClient
    from .profile_import.client import AsyncProfileImportClient, ProfileImportClient
    from .roadmap.client import AsyncRoadmapClient, RoadmapClient
    from .shares.client import AsyncSharesClient, SharesClient
    from .users.client import AsyncUsersClient, UsersClient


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



    api_key : str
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
        api_key="YOUR_API_KEY",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        api_key: str,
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
            api_key=api_key,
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
        self._health: typing.Optional[HealthClient] = None
        self._users: typing.Optional[UsersClient] = None
        self._roadmap: typing.Optional[RoadmapClient] = None
        self._changelog: typing.Optional[ChangelogClient] = None
        self._git_hub: typing.Optional[GitHubClient] = None
        self._authentication: typing.Optional[AuthenticationClient] = None
        self._api_keys: typing.Optional[ApiKeysClient] = None
        self._profile: typing.Optional[ProfileClient] = None
        self._profile_import: typing.Optional[ProfileImportClient] = None
        self._documents: typing.Optional[DocumentsClient] = None
        self._ats: typing.Optional[AtsClient] = None
        self._ai: typing.Optional[AiClient] = None
        self._portfolios: typing.Optional[PortfoliosClient] = None
        self._portfolio_assets: typing.Optional[PortfolioAssetsClient] = None
        self._billing: typing.Optional[BillingClient] = None
        self._shares: typing.Optional[SharesClient] = None
        self._affiliates: typing.Optional[AffiliatesClient] = None
        self._ambassador: typing.Optional[AmbassadorClient] = None

    @property
    def health(self):
        if self._health is None:
            from .health.client import HealthClient

            self._health = HealthClient(client_wrapper=self._client_wrapper)
        return self._health

    @property
    def users(self):
        if self._users is None:
            from .users.client import UsersClient

            self._users = UsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def roadmap(self):
        if self._roadmap is None:
            from .roadmap.client import RoadmapClient

            self._roadmap = RoadmapClient(client_wrapper=self._client_wrapper)
        return self._roadmap

    @property
    def changelog(self):
        if self._changelog is None:
            from .changelog.client import ChangelogClient

            self._changelog = ChangelogClient(client_wrapper=self._client_wrapper)
        return self._changelog

    @property
    def git_hub(self):
        if self._git_hub is None:
            from .git_hub.client import GitHubClient

            self._git_hub = GitHubClient(client_wrapper=self._client_wrapper)
        return self._git_hub

    @property
    def authentication(self):
        if self._authentication is None:
            from .authentication.client import AuthenticationClient

            self._authentication = AuthenticationClient(client_wrapper=self._client_wrapper)
        return self._authentication

    @property
    def api_keys(self):
        if self._api_keys is None:
            from .api_keys.client import ApiKeysClient

            self._api_keys = ApiKeysClient(client_wrapper=self._client_wrapper)
        return self._api_keys

    @property
    def profile(self):
        if self._profile is None:
            from .profile.client import ProfileClient

            self._profile = ProfileClient(client_wrapper=self._client_wrapper)
        return self._profile

    @property
    def profile_import(self):
        if self._profile_import is None:
            from .profile_import.client import ProfileImportClient

            self._profile_import = ProfileImportClient(client_wrapper=self._client_wrapper)
        return self._profile_import

    @property
    def documents(self):
        if self._documents is None:
            from .documents.client import DocumentsClient

            self._documents = DocumentsClient(client_wrapper=self._client_wrapper)
        return self._documents

    @property
    def ats(self):
        if self._ats is None:
            from .ats.client import AtsClient

            self._ats = AtsClient(client_wrapper=self._client_wrapper)
        return self._ats

    @property
    def ai(self):
        if self._ai is None:
            from .ai.client import AiClient

            self._ai = AiClient(client_wrapper=self._client_wrapper)
        return self._ai

    @property
    def portfolios(self):
        if self._portfolios is None:
            from .portfolios.client import PortfoliosClient

            self._portfolios = PortfoliosClient(client_wrapper=self._client_wrapper)
        return self._portfolios

    @property
    def portfolio_assets(self):
        if self._portfolio_assets is None:
            from .portfolio_assets.client import PortfolioAssetsClient

            self._portfolio_assets = PortfolioAssetsClient(client_wrapper=self._client_wrapper)
        return self._portfolio_assets

    @property
    def billing(self):
        if self._billing is None:
            from .billing.client import BillingClient

            self._billing = BillingClient(client_wrapper=self._client_wrapper)
        return self._billing

    @property
    def shares(self):
        if self._shares is None:
            from .shares.client import SharesClient

            self._shares = SharesClient(client_wrapper=self._client_wrapper)
        return self._shares

    @property
    def affiliates(self):
        if self._affiliates is None:
            from .affiliates.client import AffiliatesClient

            self._affiliates = AffiliatesClient(client_wrapper=self._client_wrapper)
        return self._affiliates

    @property
    def ambassador(self):
        if self._ambassador is None:
            from .ambassador.client import AmbassadorClient

            self._ambassador = AmbassadorClient(client_wrapper=self._client_wrapper)
        return self._ambassador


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



    api_key : str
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

    client = AsyncFernApi(
        api_key="YOUR_API_KEY",
    )
    """

    def __init__(
        self,
        *,
        base_url: typing.Optional[str] = None,
        environment: FernApiEnvironment = FernApiEnvironment.DEFAULT,
        api_key: str,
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
            api_key=api_key,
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
        self._health: typing.Optional[AsyncHealthClient] = None
        self._users: typing.Optional[AsyncUsersClient] = None
        self._roadmap: typing.Optional[AsyncRoadmapClient] = None
        self._changelog: typing.Optional[AsyncChangelogClient] = None
        self._git_hub: typing.Optional[AsyncGitHubClient] = None
        self._authentication: typing.Optional[AsyncAuthenticationClient] = None
        self._api_keys: typing.Optional[AsyncApiKeysClient] = None
        self._profile: typing.Optional[AsyncProfileClient] = None
        self._profile_import: typing.Optional[AsyncProfileImportClient] = None
        self._documents: typing.Optional[AsyncDocumentsClient] = None
        self._ats: typing.Optional[AsyncAtsClient] = None
        self._ai: typing.Optional[AsyncAiClient] = None
        self._portfolios: typing.Optional[AsyncPortfoliosClient] = None
        self._portfolio_assets: typing.Optional[AsyncPortfolioAssetsClient] = None
        self._billing: typing.Optional[AsyncBillingClient] = None
        self._shares: typing.Optional[AsyncSharesClient] = None
        self._affiliates: typing.Optional[AsyncAffiliatesClient] = None
        self._ambassador: typing.Optional[AsyncAmbassadorClient] = None

    @property
    def health(self):
        if self._health is None:
            from .health.client import AsyncHealthClient

            self._health = AsyncHealthClient(client_wrapper=self._client_wrapper)
        return self._health

    @property
    def users(self):
        if self._users is None:
            from .users.client import AsyncUsersClient

            self._users = AsyncUsersClient(client_wrapper=self._client_wrapper)
        return self._users

    @property
    def roadmap(self):
        if self._roadmap is None:
            from .roadmap.client import AsyncRoadmapClient

            self._roadmap = AsyncRoadmapClient(client_wrapper=self._client_wrapper)
        return self._roadmap

    @property
    def changelog(self):
        if self._changelog is None:
            from .changelog.client import AsyncChangelogClient

            self._changelog = AsyncChangelogClient(client_wrapper=self._client_wrapper)
        return self._changelog

    @property
    def git_hub(self):
        if self._git_hub is None:
            from .git_hub.client import AsyncGitHubClient

            self._git_hub = AsyncGitHubClient(client_wrapper=self._client_wrapper)
        return self._git_hub

    @property
    def authentication(self):
        if self._authentication is None:
            from .authentication.client import AsyncAuthenticationClient

            self._authentication = AsyncAuthenticationClient(client_wrapper=self._client_wrapper)
        return self._authentication

    @property
    def api_keys(self):
        if self._api_keys is None:
            from .api_keys.client import AsyncApiKeysClient

            self._api_keys = AsyncApiKeysClient(client_wrapper=self._client_wrapper)
        return self._api_keys

    @property
    def profile(self):
        if self._profile is None:
            from .profile.client import AsyncProfileClient

            self._profile = AsyncProfileClient(client_wrapper=self._client_wrapper)
        return self._profile

    @property
    def profile_import(self):
        if self._profile_import is None:
            from .profile_import.client import AsyncProfileImportClient

            self._profile_import = AsyncProfileImportClient(client_wrapper=self._client_wrapper)
        return self._profile_import

    @property
    def documents(self):
        if self._documents is None:
            from .documents.client import AsyncDocumentsClient

            self._documents = AsyncDocumentsClient(client_wrapper=self._client_wrapper)
        return self._documents

    @property
    def ats(self):
        if self._ats is None:
            from .ats.client import AsyncAtsClient

            self._ats = AsyncAtsClient(client_wrapper=self._client_wrapper)
        return self._ats

    @property
    def ai(self):
        if self._ai is None:
            from .ai.client import AsyncAiClient

            self._ai = AsyncAiClient(client_wrapper=self._client_wrapper)
        return self._ai

    @property
    def portfolios(self):
        if self._portfolios is None:
            from .portfolios.client import AsyncPortfoliosClient

            self._portfolios = AsyncPortfoliosClient(client_wrapper=self._client_wrapper)
        return self._portfolios

    @property
    def portfolio_assets(self):
        if self._portfolio_assets is None:
            from .portfolio_assets.client import AsyncPortfolioAssetsClient

            self._portfolio_assets = AsyncPortfolioAssetsClient(client_wrapper=self._client_wrapper)
        return self._portfolio_assets

    @property
    def billing(self):
        if self._billing is None:
            from .billing.client import AsyncBillingClient

            self._billing = AsyncBillingClient(client_wrapper=self._client_wrapper)
        return self._billing

    @property
    def shares(self):
        if self._shares is None:
            from .shares.client import AsyncSharesClient

            self._shares = AsyncSharesClient(client_wrapper=self._client_wrapper)
        return self._shares

    @property
    def affiliates(self):
        if self._affiliates is None:
            from .affiliates.client import AsyncAffiliatesClient

            self._affiliates = AsyncAffiliatesClient(client_wrapper=self._client_wrapper)
        return self._affiliates

    @property
    def ambassador(self):
        if self._ambassador is None:
            from .ambassador.client import AsyncAmbassadorClient

            self._ambassador = AsyncAmbassadorClient(client_wrapper=self._client_wrapper)
        return self._ambassador


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
