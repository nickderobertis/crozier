

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger

if typing.TYPE_CHECKING:
    from .discordservice.client import AsyncDiscordserviceClient, DiscordserviceClient
    from .donateservice.client import AsyncDonateserviceClient, DonateserviceClient
    from .hungergamesservice.client import AsyncHungergamesserviceClient, HungergamesserviceClient
    from .imperialpointservice.client import AsyncImperialpointserviceClient, ImperialpointserviceClient
    from .kitdefservice.client import AsyncKitdefserviceClient, KitdefserviceClient
    from .kitservice.client import AsyncKitserviceClient, KitserviceClient
    from .leaderboardservice.client import AsyncLeaderboardserviceClient, LeaderboardserviceClient
    from .mailservice.client import AsyncMailserviceClient, MailserviceClient
    from .mediaservice.client import AsyncMediaserviceClient, MediaserviceClient
    from .newsservice.client import AsyncNewsserviceClient, NewsserviceClient
    from .notificationservice.client import AsyncNotificationserviceClient, NotificationserviceClient
    from .progressionservice.client import AsyncProgressionserviceClient, ProgressionserviceClient
    from .referralservice.client import AsyncReferralserviceClient, ReferralserviceClient
    from .ruleservice.client import AsyncRuleserviceClient, RuleserviceClient
    from .serverinfoservice.client import AsyncServerinfoserviceClient, ServerinfoserviceClient
    from .settlementservice.client import AsyncSettlementserviceClient, SettlementserviceClient
    from .settlementtagservice.client import AsyncSettlementtagserviceClient, SettlementtagserviceClient
    from .statsservice.client import AsyncStatsserviceClient, StatsserviceClient
    from .trademarketservice.client import AsyncTrademarketserviceClient, TrademarketserviceClient
    from .userservice.client import AsyncUserserviceClient, UserserviceClient
    from .verificationservice.client import AsyncVerificationserviceClient, VerificationserviceClient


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
        self._settlementservice: typing.Optional[SettlementserviceClient] = None
        self._discordservice: typing.Optional[DiscordserviceClient] = None
        self._donateservice: typing.Optional[DonateserviceClient] = None
        self._hungergamesservice: typing.Optional[HungergamesserviceClient] = None
        self._imperialpointservice: typing.Optional[ImperialpointserviceClient] = None
        self._trademarketservice: typing.Optional[TrademarketserviceClient] = None
        self._kitdefservice: typing.Optional[KitdefserviceClient] = None
        self._kitservice: typing.Optional[KitserviceClient] = None
        self._leaderboardservice: typing.Optional[LeaderboardserviceClient] = None
        self._mailservice: typing.Optional[MailserviceClient] = None
        self._mediaservice: typing.Optional[MediaserviceClient] = None
        self._newsservice: typing.Optional[NewsserviceClient] = None
        self._notificationservice: typing.Optional[NotificationserviceClient] = None
        self._progressionservice: typing.Optional[ProgressionserviceClient] = None
        self._referralservice: typing.Optional[ReferralserviceClient] = None
        self._ruleservice: typing.Optional[RuleserviceClient] = None
        self._serverinfoservice: typing.Optional[ServerinfoserviceClient] = None
        self._settlementtagservice: typing.Optional[SettlementtagserviceClient] = None
        self._statsservice: typing.Optional[StatsserviceClient] = None
        self._verificationservice: typing.Optional[VerificationserviceClient] = None
        self._userservice: typing.Optional[UserserviceClient] = None

    @property
    def settlementservice(self):
        if self._settlementservice is None:
            from .settlementservice.client import SettlementserviceClient

            self._settlementservice = SettlementserviceClient(client_wrapper=self._client_wrapper)
        return self._settlementservice

    @property
    def discordservice(self):
        if self._discordservice is None:
            from .discordservice.client import DiscordserviceClient

            self._discordservice = DiscordserviceClient(client_wrapper=self._client_wrapper)
        return self._discordservice

    @property
    def donateservice(self):
        if self._donateservice is None:
            from .donateservice.client import DonateserviceClient

            self._donateservice = DonateserviceClient(client_wrapper=self._client_wrapper)
        return self._donateservice

    @property
    def hungergamesservice(self):
        if self._hungergamesservice is None:
            from .hungergamesservice.client import HungergamesserviceClient

            self._hungergamesservice = HungergamesserviceClient(client_wrapper=self._client_wrapper)
        return self._hungergamesservice

    @property
    def imperialpointservice(self):
        if self._imperialpointservice is None:
            from .imperialpointservice.client import ImperialpointserviceClient

            self._imperialpointservice = ImperialpointserviceClient(client_wrapper=self._client_wrapper)
        return self._imperialpointservice

    @property
    def trademarketservice(self):
        if self._trademarketservice is None:
            from .trademarketservice.client import TrademarketserviceClient

            self._trademarketservice = TrademarketserviceClient(client_wrapper=self._client_wrapper)
        return self._trademarketservice

    @property
    def kitdefservice(self):
        if self._kitdefservice is None:
            from .kitdefservice.client import KitdefserviceClient

            self._kitdefservice = KitdefserviceClient(client_wrapper=self._client_wrapper)
        return self._kitdefservice

    @property
    def kitservice(self):
        if self._kitservice is None:
            from .kitservice.client import KitserviceClient

            self._kitservice = KitserviceClient(client_wrapper=self._client_wrapper)
        return self._kitservice

    @property
    def leaderboardservice(self):
        if self._leaderboardservice is None:
            from .leaderboardservice.client import LeaderboardserviceClient

            self._leaderboardservice = LeaderboardserviceClient(client_wrapper=self._client_wrapper)
        return self._leaderboardservice

    @property
    def mailservice(self):
        if self._mailservice is None:
            from .mailservice.client import MailserviceClient

            self._mailservice = MailserviceClient(client_wrapper=self._client_wrapper)
        return self._mailservice

    @property
    def mediaservice(self):
        if self._mediaservice is None:
            from .mediaservice.client import MediaserviceClient

            self._mediaservice = MediaserviceClient(client_wrapper=self._client_wrapper)
        return self._mediaservice

    @property
    def newsservice(self):
        if self._newsservice is None:
            from .newsservice.client import NewsserviceClient

            self._newsservice = NewsserviceClient(client_wrapper=self._client_wrapper)
        return self._newsservice

    @property
    def notificationservice(self):
        if self._notificationservice is None:
            from .notificationservice.client import NotificationserviceClient

            self._notificationservice = NotificationserviceClient(client_wrapper=self._client_wrapper)
        return self._notificationservice

    @property
    def progressionservice(self):
        if self._progressionservice is None:
            from .progressionservice.client import ProgressionserviceClient

            self._progressionservice = ProgressionserviceClient(client_wrapper=self._client_wrapper)
        return self._progressionservice

    @property
    def referralservice(self):
        if self._referralservice is None:
            from .referralservice.client import ReferralserviceClient

            self._referralservice = ReferralserviceClient(client_wrapper=self._client_wrapper)
        return self._referralservice

    @property
    def ruleservice(self):
        if self._ruleservice is None:
            from .ruleservice.client import RuleserviceClient

            self._ruleservice = RuleserviceClient(client_wrapper=self._client_wrapper)
        return self._ruleservice

    @property
    def serverinfoservice(self):
        if self._serverinfoservice is None:
            from .serverinfoservice.client import ServerinfoserviceClient

            self._serverinfoservice = ServerinfoserviceClient(client_wrapper=self._client_wrapper)
        return self._serverinfoservice

    @property
    def settlementtagservice(self):
        if self._settlementtagservice is None:
            from .settlementtagservice.client import SettlementtagserviceClient

            self._settlementtagservice = SettlementtagserviceClient(client_wrapper=self._client_wrapper)
        return self._settlementtagservice

    @property
    def statsservice(self):
        if self._statsservice is None:
            from .statsservice.client import StatsserviceClient

            self._statsservice = StatsserviceClient(client_wrapper=self._client_wrapper)
        return self._statsservice

    @property
    def verificationservice(self):
        if self._verificationservice is None:
            from .verificationservice.client import VerificationserviceClient

            self._verificationservice = VerificationserviceClient(client_wrapper=self._client_wrapper)
        return self._verificationservice

    @property
    def userservice(self):
        if self._userservice is None:
            from .userservice.client import UserserviceClient

            self._userservice = UserserviceClient(client_wrapper=self._client_wrapper)
        return self._userservice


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
        self._settlementservice: typing.Optional[AsyncSettlementserviceClient] = None
        self._discordservice: typing.Optional[AsyncDiscordserviceClient] = None
        self._donateservice: typing.Optional[AsyncDonateserviceClient] = None
        self._hungergamesservice: typing.Optional[AsyncHungergamesserviceClient] = None
        self._imperialpointservice: typing.Optional[AsyncImperialpointserviceClient] = None
        self._trademarketservice: typing.Optional[AsyncTrademarketserviceClient] = None
        self._kitdefservice: typing.Optional[AsyncKitdefserviceClient] = None
        self._kitservice: typing.Optional[AsyncKitserviceClient] = None
        self._leaderboardservice: typing.Optional[AsyncLeaderboardserviceClient] = None
        self._mailservice: typing.Optional[AsyncMailserviceClient] = None
        self._mediaservice: typing.Optional[AsyncMediaserviceClient] = None
        self._newsservice: typing.Optional[AsyncNewsserviceClient] = None
        self._notificationservice: typing.Optional[AsyncNotificationserviceClient] = None
        self._progressionservice: typing.Optional[AsyncProgressionserviceClient] = None
        self._referralservice: typing.Optional[AsyncReferralserviceClient] = None
        self._ruleservice: typing.Optional[AsyncRuleserviceClient] = None
        self._serverinfoservice: typing.Optional[AsyncServerinfoserviceClient] = None
        self._settlementtagservice: typing.Optional[AsyncSettlementtagserviceClient] = None
        self._statsservice: typing.Optional[AsyncStatsserviceClient] = None
        self._verificationservice: typing.Optional[AsyncVerificationserviceClient] = None
        self._userservice: typing.Optional[AsyncUserserviceClient] = None

    @property
    def settlementservice(self):
        if self._settlementservice is None:
            from .settlementservice.client import AsyncSettlementserviceClient

            self._settlementservice = AsyncSettlementserviceClient(client_wrapper=self._client_wrapper)
        return self._settlementservice

    @property
    def discordservice(self):
        if self._discordservice is None:
            from .discordservice.client import AsyncDiscordserviceClient

            self._discordservice = AsyncDiscordserviceClient(client_wrapper=self._client_wrapper)
        return self._discordservice

    @property
    def donateservice(self):
        if self._donateservice is None:
            from .donateservice.client import AsyncDonateserviceClient

            self._donateservice = AsyncDonateserviceClient(client_wrapper=self._client_wrapper)
        return self._donateservice

    @property
    def hungergamesservice(self):
        if self._hungergamesservice is None:
            from .hungergamesservice.client import AsyncHungergamesserviceClient

            self._hungergamesservice = AsyncHungergamesserviceClient(client_wrapper=self._client_wrapper)
        return self._hungergamesservice

    @property
    def imperialpointservice(self):
        if self._imperialpointservice is None:
            from .imperialpointservice.client import AsyncImperialpointserviceClient

            self._imperialpointservice = AsyncImperialpointserviceClient(client_wrapper=self._client_wrapper)
        return self._imperialpointservice

    @property
    def trademarketservice(self):
        if self._trademarketservice is None:
            from .trademarketservice.client import AsyncTrademarketserviceClient

            self._trademarketservice = AsyncTrademarketserviceClient(client_wrapper=self._client_wrapper)
        return self._trademarketservice

    @property
    def kitdefservice(self):
        if self._kitdefservice is None:
            from .kitdefservice.client import AsyncKitdefserviceClient

            self._kitdefservice = AsyncKitdefserviceClient(client_wrapper=self._client_wrapper)
        return self._kitdefservice

    @property
    def kitservice(self):
        if self._kitservice is None:
            from .kitservice.client import AsyncKitserviceClient

            self._kitservice = AsyncKitserviceClient(client_wrapper=self._client_wrapper)
        return self._kitservice

    @property
    def leaderboardservice(self):
        if self._leaderboardservice is None:
            from .leaderboardservice.client import AsyncLeaderboardserviceClient

            self._leaderboardservice = AsyncLeaderboardserviceClient(client_wrapper=self._client_wrapper)
        return self._leaderboardservice

    @property
    def mailservice(self):
        if self._mailservice is None:
            from .mailservice.client import AsyncMailserviceClient

            self._mailservice = AsyncMailserviceClient(client_wrapper=self._client_wrapper)
        return self._mailservice

    @property
    def mediaservice(self):
        if self._mediaservice is None:
            from .mediaservice.client import AsyncMediaserviceClient

            self._mediaservice = AsyncMediaserviceClient(client_wrapper=self._client_wrapper)
        return self._mediaservice

    @property
    def newsservice(self):
        if self._newsservice is None:
            from .newsservice.client import AsyncNewsserviceClient

            self._newsservice = AsyncNewsserviceClient(client_wrapper=self._client_wrapper)
        return self._newsservice

    @property
    def notificationservice(self):
        if self._notificationservice is None:
            from .notificationservice.client import AsyncNotificationserviceClient

            self._notificationservice = AsyncNotificationserviceClient(client_wrapper=self._client_wrapper)
        return self._notificationservice

    @property
    def progressionservice(self):
        if self._progressionservice is None:
            from .progressionservice.client import AsyncProgressionserviceClient

            self._progressionservice = AsyncProgressionserviceClient(client_wrapper=self._client_wrapper)
        return self._progressionservice

    @property
    def referralservice(self):
        if self._referralservice is None:
            from .referralservice.client import AsyncReferralserviceClient

            self._referralservice = AsyncReferralserviceClient(client_wrapper=self._client_wrapper)
        return self._referralservice

    @property
    def ruleservice(self):
        if self._ruleservice is None:
            from .ruleservice.client import AsyncRuleserviceClient

            self._ruleservice = AsyncRuleserviceClient(client_wrapper=self._client_wrapper)
        return self._ruleservice

    @property
    def serverinfoservice(self):
        if self._serverinfoservice is None:
            from .serverinfoservice.client import AsyncServerinfoserviceClient

            self._serverinfoservice = AsyncServerinfoserviceClient(client_wrapper=self._client_wrapper)
        return self._serverinfoservice

    @property
    def settlementtagservice(self):
        if self._settlementtagservice is None:
            from .settlementtagservice.client import AsyncSettlementtagserviceClient

            self._settlementtagservice = AsyncSettlementtagserviceClient(client_wrapper=self._client_wrapper)
        return self._settlementtagservice

    @property
    def statsservice(self):
        if self._statsservice is None:
            from .statsservice.client import AsyncStatsserviceClient

            self._statsservice = AsyncStatsserviceClient(client_wrapper=self._client_wrapper)
        return self._statsservice

    @property
    def verificationservice(self):
        if self._verificationservice is None:
            from .verificationservice.client import AsyncVerificationserviceClient

            self._verificationservice = AsyncVerificationserviceClient(client_wrapper=self._client_wrapper)
        return self._verificationservice

    @property
    def userservice(self):
        if self._userservice is None:
            from .userservice.client import AsyncUserserviceClient

            self._userservice = AsyncUserserviceClient(client_wrapper=self._client_wrapper)
        return self._userservice
