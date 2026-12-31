

from __future__ import annotations

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .environment import FernApiEnvironment

if typing.TYPE_CHECKING:
    from .authinfo.client import AsyncAuthinfoClient, AuthinfoClient
    from .blobs.client import AsyncBlobsClient, BlobsClient
    from .events.client import AsyncEventsClient, EventsClient
    from .items.client import AsyncItemsClient, ItemsClient
    from .keys.client import AsyncKeysClient, KeysClient
    from .kvpairs.client import AsyncKvpairsClient, KvpairsClient
    from .locationrules.client import AsyncLocationrulesClient, LocationrulesClient
    from .locations.client import AsyncLocationsClient, LocationsClient
    from .presences.client import AsyncPresencesClient, PresencesClient
    from .services.client import AsyncServicesClient, ServicesClient
    from .sets.client import AsyncSetsClient, SetsClient
    from .spots.client import AsyncSpotsClient, SpotsClient
    from .spotsets.client import AsyncSpotsetsClient, SpotsetsClient
    from .subscriptions.client import AsyncSubscriptionsClient, SubscriptionsClient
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



    customer : typing.Optional[str]
        Server URL variable for 'customer'. Defaults to 'brain'.

    protocol : typing.Optional[str]
        Server URL variable for 'protocol'. Defaults to 'https'.

    tld : typing.Optional[str]
        Server URL variable for 'tld'. Defaults to 'cloud'.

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
        customer: typing.Optional[str] = None,
        protocol: typing.Optional[str] = None,
        tld: typing.Optional[str] = None,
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
        if customer is not None or protocol is not None or tld is not None:
            _customer = customer if customer is not None else "brain"
            _protocol = protocol if protocol is not None else "https"
            _tld = tld if tld is not None else "cloud"
            _environment_url_templates = {
                FernApiEnvironment.DEFAULT: "{protocol}://{customer}.intellifi.{tld}/api",
            }
            _url_template = _environment_url_templates.get(environment, "{protocol}://{customer}.intellifi.{tld}/api")
            if base_url is None:
                base_url = _url_template.format(customer=_customer, protocol=_protocol, tld=_tld)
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
        self._authinfo: typing.Optional[AuthinfoClient] = None
        self._blobs: typing.Optional[BlobsClient] = None
        self._events: typing.Optional[EventsClient] = None
        self._items: typing.Optional[ItemsClient] = None
        self._keys: typing.Optional[KeysClient] = None
        self._kvpairs: typing.Optional[KvpairsClient] = None
        self._locationrules: typing.Optional[LocationrulesClient] = None
        self._locations: typing.Optional[LocationsClient] = None
        self._presences: typing.Optional[PresencesClient] = None
        self._services: typing.Optional[ServicesClient] = None
        self._sets: typing.Optional[SetsClient] = None
        self._spots: typing.Optional[SpotsClient] = None
        self._spotsets: typing.Optional[SpotsetsClient] = None
        self._subscriptions: typing.Optional[SubscriptionsClient] = None
        self._users: typing.Optional[UsersClient] = None

    @property
    def authinfo(self):
        if self._authinfo is None:
            from .authinfo.client import AuthinfoClient

            self._authinfo = AuthinfoClient(client_wrapper=self._client_wrapper)
        return self._authinfo

    @property
    def blobs(self):
        if self._blobs is None:
            from .blobs.client import BlobsClient

            self._blobs = BlobsClient(client_wrapper=self._client_wrapper)
        return self._blobs

    @property
    def events(self):
        if self._events is None:
            from .events.client import EventsClient

            self._events = EventsClient(client_wrapper=self._client_wrapper)
        return self._events

    @property
    def items(self):
        if self._items is None:
            from .items.client import ItemsClient

            self._items = ItemsClient(client_wrapper=self._client_wrapper)
        return self._items

    @property
    def keys(self):
        if self._keys is None:
            from .keys.client import KeysClient

            self._keys = KeysClient(client_wrapper=self._client_wrapper)
        return self._keys

    @property
    def kvpairs(self):
        if self._kvpairs is None:
            from .kvpairs.client import KvpairsClient

            self._kvpairs = KvpairsClient(client_wrapper=self._client_wrapper)
        return self._kvpairs

    @property
    def locationrules(self):
        if self._locationrules is None:
            from .locationrules.client import LocationrulesClient

            self._locationrules = LocationrulesClient(client_wrapper=self._client_wrapper)
        return self._locationrules

    @property
    def locations(self):
        if self._locations is None:
            from .locations.client import LocationsClient

            self._locations = LocationsClient(client_wrapper=self._client_wrapper)
        return self._locations

    @property
    def presences(self):
        if self._presences is None:
            from .presences.client import PresencesClient

            self._presences = PresencesClient(client_wrapper=self._client_wrapper)
        return self._presences

    @property
    def services(self):
        if self._services is None:
            from .services.client import ServicesClient

            self._services = ServicesClient(client_wrapper=self._client_wrapper)
        return self._services

    @property
    def sets(self):
        if self._sets is None:
            from .sets.client import SetsClient

            self._sets = SetsClient(client_wrapper=self._client_wrapper)
        return self._sets

    @property
    def spots(self):
        if self._spots is None:
            from .spots.client import SpotsClient

            self._spots = SpotsClient(client_wrapper=self._client_wrapper)
        return self._spots

    @property
    def spotsets(self):
        if self._spotsets is None:
            from .spotsets.client import SpotsetsClient

            self._spotsets = SpotsetsClient(client_wrapper=self._client_wrapper)
        return self._spotsets

    @property
    def subscriptions(self):
        if self._subscriptions is None:
            from .subscriptions.client import SubscriptionsClient

            self._subscriptions = SubscriptionsClient(client_wrapper=self._client_wrapper)
        return self._subscriptions

    @property
    def users(self):
        if self._users is None:
            from .users.client import UsersClient

            self._users = UsersClient(client_wrapper=self._client_wrapper)
        return self._users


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



    customer : typing.Optional[str]
        Server URL variable for 'customer'. Defaults to 'brain'.

    protocol : typing.Optional[str]
        Server URL variable for 'protocol'. Defaults to 'https'.

    tld : typing.Optional[str]
        Server URL variable for 'tld'. Defaults to 'cloud'.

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
        customer: typing.Optional[str] = None,
        protocol: typing.Optional[str] = None,
        tld: typing.Optional[str] = None,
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
        if customer is not None or protocol is not None or tld is not None:
            _customer = customer if customer is not None else "brain"
            _protocol = protocol if protocol is not None else "https"
            _tld = tld if tld is not None else "cloud"
            _environment_url_templates = {
                FernApiEnvironment.DEFAULT: "{protocol}://{customer}.intellifi.{tld}/api",
            }
            _url_template = _environment_url_templates.get(environment, "{protocol}://{customer}.intellifi.{tld}/api")
            if base_url is None:
                base_url = _url_template.format(customer=_customer, protocol=_protocol, tld=_tld)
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
        self._authinfo: typing.Optional[AsyncAuthinfoClient] = None
        self._blobs: typing.Optional[AsyncBlobsClient] = None
        self._events: typing.Optional[AsyncEventsClient] = None
        self._items: typing.Optional[AsyncItemsClient] = None
        self._keys: typing.Optional[AsyncKeysClient] = None
        self._kvpairs: typing.Optional[AsyncKvpairsClient] = None
        self._locationrules: typing.Optional[AsyncLocationrulesClient] = None
        self._locations: typing.Optional[AsyncLocationsClient] = None
        self._presences: typing.Optional[AsyncPresencesClient] = None
        self._services: typing.Optional[AsyncServicesClient] = None
        self._sets: typing.Optional[AsyncSetsClient] = None
        self._spots: typing.Optional[AsyncSpotsClient] = None
        self._spotsets: typing.Optional[AsyncSpotsetsClient] = None
        self._subscriptions: typing.Optional[AsyncSubscriptionsClient] = None
        self._users: typing.Optional[AsyncUsersClient] = None

    @property
    def authinfo(self):
        if self._authinfo is None:
            from .authinfo.client import AsyncAuthinfoClient

            self._authinfo = AsyncAuthinfoClient(client_wrapper=self._client_wrapper)
        return self._authinfo

    @property
    def blobs(self):
        if self._blobs is None:
            from .blobs.client import AsyncBlobsClient

            self._blobs = AsyncBlobsClient(client_wrapper=self._client_wrapper)
        return self._blobs

    @property
    def events(self):
        if self._events is None:
            from .events.client import AsyncEventsClient

            self._events = AsyncEventsClient(client_wrapper=self._client_wrapper)
        return self._events

    @property
    def items(self):
        if self._items is None:
            from .items.client import AsyncItemsClient

            self._items = AsyncItemsClient(client_wrapper=self._client_wrapper)
        return self._items

    @property
    def keys(self):
        if self._keys is None:
            from .keys.client import AsyncKeysClient

            self._keys = AsyncKeysClient(client_wrapper=self._client_wrapper)
        return self._keys

    @property
    def kvpairs(self):
        if self._kvpairs is None:
            from .kvpairs.client import AsyncKvpairsClient

            self._kvpairs = AsyncKvpairsClient(client_wrapper=self._client_wrapper)
        return self._kvpairs

    @property
    def locationrules(self):
        if self._locationrules is None:
            from .locationrules.client import AsyncLocationrulesClient

            self._locationrules = AsyncLocationrulesClient(client_wrapper=self._client_wrapper)
        return self._locationrules

    @property
    def locations(self):
        if self._locations is None:
            from .locations.client import AsyncLocationsClient

            self._locations = AsyncLocationsClient(client_wrapper=self._client_wrapper)
        return self._locations

    @property
    def presences(self):
        if self._presences is None:
            from .presences.client import AsyncPresencesClient

            self._presences = AsyncPresencesClient(client_wrapper=self._client_wrapper)
        return self._presences

    @property
    def services(self):
        if self._services is None:
            from .services.client import AsyncServicesClient

            self._services = AsyncServicesClient(client_wrapper=self._client_wrapper)
        return self._services

    @property
    def sets(self):
        if self._sets is None:
            from .sets.client import AsyncSetsClient

            self._sets = AsyncSetsClient(client_wrapper=self._client_wrapper)
        return self._sets

    @property
    def spots(self):
        if self._spots is None:
            from .spots.client import AsyncSpotsClient

            self._spots = AsyncSpotsClient(client_wrapper=self._client_wrapper)
        return self._spots

    @property
    def spotsets(self):
        if self._spotsets is None:
            from .spotsets.client import AsyncSpotsetsClient

            self._spotsets = AsyncSpotsetsClient(client_wrapper=self._client_wrapper)
        return self._spotsets

    @property
    def subscriptions(self):
        if self._subscriptions is None:
            from .subscriptions.client import AsyncSubscriptionsClient

            self._subscriptions = AsyncSubscriptionsClient(client_wrapper=self._client_wrapper)
        return self._subscriptions

    @property
    def users(self):
        if self._users is None:
            from .users.client import AsyncUsersClient

            self._users = AsyncUsersClient(client_wrapper=self._client_wrapper)
        return self._users


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
