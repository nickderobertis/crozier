

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .characters.client import AsyncCharactersClient, CharactersClient
    from .health.client import AsyncHealthClient, HealthClient
    from .movies.client import AsyncMoviesClient, MoviesClient
    from .people.client import AsyncPeopleClient, PeopleClient
    from .post_credit_scenes.client import AsyncPostCreditScenesClient, PostCreditScenesClient
    from .search.client import AsyncSearchClient, SearchClient
    from .stats.client import AsyncStatsClient, StatsClient
    from .timeline.client import AsyncTimelineClient, TimelineClient
    from .titles.client import AsyncTitlesClient, TitlesClient
    from .tv_shows.client import AsyncTvShowsClient, TvShowsClient
    from .upcoming.client import AsyncUpcomingClient, UpcomingClient


class FernApi:
    """
    Use this class to access the different functions within the SDK. You can instantiate any number of clients with different configuration that will propagate to these functions.

    Parameters
    ----------
    base_url : typing.Optional[str]
        The base url to use for requests from the client.

    environment : FernApiEnvironment
        The environment to use for requests from the client. from .environment import FernApiEnvironment



        Defaults to FernApiEnvironment.PRODUCTION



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
        environment: FernApiEnvironment = FernApiEnvironment.PRODUCTION,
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
        self._health: typing.Optional[HealthClient] = None
        self._movies: typing.Optional[MoviesClient] = None
        self._tv_shows: typing.Optional[TvShowsClient] = None
        self._characters: typing.Optional[CharactersClient] = None
        self._people: typing.Optional[PeopleClient] = None
        self._post_credit_scenes: typing.Optional[PostCreditScenesClient] = None
        self._timeline: typing.Optional[TimelineClient] = None
        self._upcoming: typing.Optional[UpcomingClient] = None
        self._titles: typing.Optional[TitlesClient] = None
        self._stats: typing.Optional[StatsClient] = None
        self._search: typing.Optional[SearchClient] = None

    @property
    def health(self):
        if self._health is None:
            from .health.client import HealthClient

            self._health = HealthClient(client_wrapper=self._client_wrapper)
        return self._health

    @property
    def movies(self):
        if self._movies is None:
            from .movies.client import MoviesClient

            self._movies = MoviesClient(client_wrapper=self._client_wrapper)
        return self._movies

    @property
    def tv_shows(self):
        if self._tv_shows is None:
            from .tv_shows.client import TvShowsClient

            self._tv_shows = TvShowsClient(client_wrapper=self._client_wrapper)
        return self._tv_shows

    @property
    def characters(self):
        if self._characters is None:
            from .characters.client import CharactersClient

            self._characters = CharactersClient(client_wrapper=self._client_wrapper)
        return self._characters

    @property
    def people(self):
        if self._people is None:
            from .people.client import PeopleClient

            self._people = PeopleClient(client_wrapper=self._client_wrapper)
        return self._people

    @property
    def post_credit_scenes(self):
        if self._post_credit_scenes is None:
            from .post_credit_scenes.client import PostCreditScenesClient

            self._post_credit_scenes = PostCreditScenesClient(client_wrapper=self._client_wrapper)
        return self._post_credit_scenes

    @property
    def timeline(self):
        if self._timeline is None:
            from .timeline.client import TimelineClient

            self._timeline = TimelineClient(client_wrapper=self._client_wrapper)
        return self._timeline

    @property
    def upcoming(self):
        if self._upcoming is None:
            from .upcoming.client import UpcomingClient

            self._upcoming = UpcomingClient(client_wrapper=self._client_wrapper)
        return self._upcoming

    @property
    def titles(self):
        if self._titles is None:
            from .titles.client import TitlesClient

            self._titles = TitlesClient(client_wrapper=self._client_wrapper)
        return self._titles

    @property
    def stats(self):
        if self._stats is None:
            from .stats.client import StatsClient

            self._stats = StatsClient(client_wrapper=self._client_wrapper)
        return self._stats

    @property
    def search(self):
        if self._search is None:
            from .search.client import SearchClient

            self._search = SearchClient(client_wrapper=self._client_wrapper)
        return self._search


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



        Defaults to FernApiEnvironment.PRODUCTION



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
        environment: FernApiEnvironment = FernApiEnvironment.PRODUCTION,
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
        self._health: typing.Optional[AsyncHealthClient] = None
        self._movies: typing.Optional[AsyncMoviesClient] = None
        self._tv_shows: typing.Optional[AsyncTvShowsClient] = None
        self._characters: typing.Optional[AsyncCharactersClient] = None
        self._people: typing.Optional[AsyncPeopleClient] = None
        self._post_credit_scenes: typing.Optional[AsyncPostCreditScenesClient] = None
        self._timeline: typing.Optional[AsyncTimelineClient] = None
        self._upcoming: typing.Optional[AsyncUpcomingClient] = None
        self._titles: typing.Optional[AsyncTitlesClient] = None
        self._stats: typing.Optional[AsyncStatsClient] = None
        self._search: typing.Optional[AsyncSearchClient] = None

    @property
    def health(self):
        if self._health is None:
            from .health.client import AsyncHealthClient

            self._health = AsyncHealthClient(client_wrapper=self._client_wrapper)
        return self._health

    @property
    def movies(self):
        if self._movies is None:
            from .movies.client import AsyncMoviesClient

            self._movies = AsyncMoviesClient(client_wrapper=self._client_wrapper)
        return self._movies

    @property
    def tv_shows(self):
        if self._tv_shows is None:
            from .tv_shows.client import AsyncTvShowsClient

            self._tv_shows = AsyncTvShowsClient(client_wrapper=self._client_wrapper)
        return self._tv_shows

    @property
    def characters(self):
        if self._characters is None:
            from .characters.client import AsyncCharactersClient

            self._characters = AsyncCharactersClient(client_wrapper=self._client_wrapper)
        return self._characters

    @property
    def people(self):
        if self._people is None:
            from .people.client import AsyncPeopleClient

            self._people = AsyncPeopleClient(client_wrapper=self._client_wrapper)
        return self._people

    @property
    def post_credit_scenes(self):
        if self._post_credit_scenes is None:
            from .post_credit_scenes.client import AsyncPostCreditScenesClient

            self._post_credit_scenes = AsyncPostCreditScenesClient(client_wrapper=self._client_wrapper)
        return self._post_credit_scenes

    @property
    def timeline(self):
        if self._timeline is None:
            from .timeline.client import AsyncTimelineClient

            self._timeline = AsyncTimelineClient(client_wrapper=self._client_wrapper)
        return self._timeline

    @property
    def upcoming(self):
        if self._upcoming is None:
            from .upcoming.client import AsyncUpcomingClient

            self._upcoming = AsyncUpcomingClient(client_wrapper=self._client_wrapper)
        return self._upcoming

    @property
    def titles(self):
        if self._titles is None:
            from .titles.client import AsyncTitlesClient

            self._titles = AsyncTitlesClient(client_wrapper=self._client_wrapper)
        return self._titles

    @property
    def stats(self):
        if self._stats is None:
            from .stats.client import AsyncStatsClient

            self._stats = AsyncStatsClient(client_wrapper=self._client_wrapper)
        return self._stats

    @property
    def search(self):
        if self._search is None:
            from .search.client import AsyncSearchClient

            self._search = AsyncSearchClient(client_wrapper=self._client_wrapper)
        return self._search


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
