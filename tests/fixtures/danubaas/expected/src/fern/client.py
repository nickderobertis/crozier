

import datetime as dt
import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .environment import FernApiEnvironment
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.alert import Alert
from .types.alert_rule import AlertRule
from .types.id import Id
from .types.post_values_request import PostValuesRequest
from .types.write_result import WriteResult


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



    api_key : str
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

    def list_alert_rules(
        self,
        *,
        after: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AlertRule]:
        """
        Use the final ID as after to retrieve the next page, stopping at an empty array.

        Parameters
        ----------
        after : typing.Optional[str]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AlertRule]
            Rule page

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )
        client.list_alert_rules()
        """
        _response = self._raw_client.list_alert_rules(after=after, limit=limit, request_options=request_options)
        return _response.data

    def create_alert_rule(
        self,
        *,
        id: str,
        sensor_id: str,
        enabled: bool,
        level_warning: float,
        level_critical: float,
        rise_warning: float,
        rise_critical: float,
        rise_period_seconds: int,
        rise_window_seconds: int,
        rise_min_seconds: int,
        level_hysteresis: float,
        rise_hysteresis: float,
        hold_seconds: int,
        stale_seconds: int,
        version: int,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlertRule:
        """
        Parameters
        ----------
        id : str

        sensor_id : str

        enabled : bool

        level_warning : float
            Warning water level in metres

        level_critical : float
            Critical water level in metres

        rise_warning : float
            Warning metres of rise per rise_period_seconds

        rise_critical : float
            Critical metres of rise per rise_period_seconds

        rise_period_seconds : int

        rise_window_seconds : int

        rise_min_seconds : int
            Must be below rise_window_seconds

        level_hysteresis : float

        rise_hysteresis : float

        hold_seconds : int
            Must not exceed stale_seconds

        stale_seconds : int
            Must be at least rise_min_seconds

        version : int
            Zero for create; current version for replacement

        updated_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertRule
            Created, including server-generated version and updated_at

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )
        client.create_alert_rule(
            id="id",
            sensor_id="sensor_id",
            enabled=True,
            level_warning=1.1,
            level_critical=1.1,
            rise_warning=1.1,
            rise_critical=1.1,
            rise_period_seconds=1,
            rise_window_seconds=1,
            rise_min_seconds=1,
            level_hysteresis=1.1,
            rise_hysteresis=1.1,
            hold_seconds=1,
            stale_seconds=1,
            version=1,
        )
        """
        _response = self._raw_client.create_alert_rule(
            id=id,
            sensor_id=sensor_id,
            enabled=enabled,
            level_warning=level_warning,
            level_critical=level_critical,
            rise_warning=rise_warning,
            rise_critical=rise_critical,
            rise_period_seconds=rise_period_seconds,
            rise_window_seconds=rise_window_seconds,
            rise_min_seconds=rise_min_seconds,
            level_hysteresis=level_hysteresis,
            rise_hysteresis=rise_hysteresis,
            hold_seconds=hold_seconds,
            stale_seconds=stale_seconds,
            version=version,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    def get_alert_rule(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> AlertRule:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertRule
            Current rule

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )
        client.get_alert_rule(
            id="id",
        )
        """
        _response = self._raw_client.get_alert_rule(id, request_options=request_options)
        return _response.data

    def replace_alert_rule(
        self,
        id_: str,
        *,
        id: str,
        sensor_id: str,
        enabled: bool,
        level_warning: float,
        level_critical: float,
        rise_warning: float,
        rise_critical: float,
        rise_period_seconds: int,
        rise_window_seconds: int,
        rise_min_seconds: int,
        level_hysteresis: float,
        rise_hysteresis: float,
        hold_seconds: int,
        stale_seconds: int,
        version: int,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlertRule:
        """
        ID and sensor_id are immutable. Existing alert conditions are retired and fresh observations are required. Set enabled=false to disable; historical records are preserved.

        Parameters
        ----------
        id_ : str

        id : str

        sensor_id : str

        enabled : bool

        level_warning : float
            Warning water level in metres

        level_critical : float
            Critical water level in metres

        rise_warning : float
            Warning metres of rise per rise_period_seconds

        rise_critical : float
            Critical metres of rise per rise_period_seconds

        rise_period_seconds : int

        rise_window_seconds : int

        rise_min_seconds : int
            Must be below rise_window_seconds

        level_hysteresis : float

        rise_hysteresis : float

        hold_seconds : int
            Must not exceed stale_seconds

        stale_seconds : int
            Must be at least rise_min_seconds

        version : int
            Zero for create; current version for replacement

        updated_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertRule
            Updated rule with incremented version

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )
        client.replace_alert_rule(
            id_="id",
            id="id",
            sensor_id="sensor_id",
            enabled=True,
            level_warning=1.1,
            level_critical=1.1,
            rise_warning=1.1,
            rise_critical=1.1,
            rise_period_seconds=1,
            rise_window_seconds=1,
            rise_min_seconds=1,
            level_hysteresis=1.1,
            rise_hysteresis=1.1,
            hold_seconds=1,
            stale_seconds=1,
            version=1,
        )
        """
        _response = self._raw_client.replace_alert_rule(
            id_,
            id=id,
            sensor_id=sensor_id,
            enabled=enabled,
            level_warning=level_warning,
            level_critical=level_critical,
            rise_warning=rise_warning,
            rise_critical=rise_critical,
            rise_period_seconds=rise_period_seconds,
            rise_window_seconds=rise_window_seconds,
            rise_min_seconds=rise_min_seconds,
            level_hysteresis=level_hysteresis,
            rise_hysteresis=rise_hysteresis,
            hold_seconds=hold_seconds,
            stale_seconds=stale_seconds,
            version=version,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    def list_alert_rule_versions(
        self,
        id: str,
        *,
        after: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[typing.Dict[str, typing.Any]]:
        """
        Parameters
        ----------
        id : str

        after : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Dict[str, typing.Any]]
            Version history ordered by version; use final version as next after

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )
        client.list_alert_rule_versions(
            id="id",
        )
        """
        _response = self._raw_client.list_alert_rule_versions(
            id, after=after, limit=limit, request_options=request_options
        )
        return _response.data

    def list_alerts(
        self,
        *,
        after: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        active: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Alert]:
        """
        Parameters
        ----------
        after : typing.Optional[int]

        limit : typing.Optional[int]

        active : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Alert]
            Ordered by ID; use final ID as after for the next page

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )
        client.list_alerts()
        """
        _response = self._raw_client.list_alerts(
            after=after, limit=limit, active=active, request_options=request_options
        )
        return _response.data

    def get_alert(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Alert:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Alert
            Alert occurrence

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )
        client.get_alert(
            id=1000000,
        )
        """
        _response = self._raw_client.get_alert(id, request_options=request_options)
        return _response.data

    def list_alert_events(
        self,
        id: int,
        *,
        after: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[typing.Dict[str, typing.Any]]:
        """
        Parameters
        ----------
        id : int

        after : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Dict[str, typing.Any]]
            Events ordered by ID; use final ID as next after

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )
        client.list_alert_events(
            id=1000000,
        )
        """
        _response = self._raw_client.list_alert_events(id, after=after, limit=limit, request_options=request_options)
        return _response.data

    def acknowledge_alert(
        self, id: int, *, note: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Actor is the authenticated shared alert-admin principal, not an individually identified person.

        Parameters
        ----------
        id : int

        note : typing.Optional[str]
            Maximum 2000 UTF-8 bytes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )
        client.acknowledge_alert(
            id=1000000,
        )
        """
        _response = self._raw_client.acknowledge_alert(id, note=note, request_options=request_options)
        return _response.data

    def get_alerting_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )
        client.get_alerting_status()
        """
        _response = self._raw_client.get_alerting_status(request_options=request_options)
        return _response.data

    def get_values(
        self,
        *,
        id: typing.Optional[Id] = None,
        after: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WriteResult:
        """
        id cannot be combined with limit or after. Unknown, empty, repeated, or
        malformed query parameters are rejected. Follow Link until absent to
        traverse all values. Pages reflect a live dataset, not a frozen snapshot.

        Parameters
        ----------
        id : typing.Optional[Id]

        after : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WriteResult
            One object with id, otherwise an array (possibly empty)

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )
        client.get_values()
        """
        _response = self._raw_client.get_values(id=id, after=after, limit=limit, request_options=request_options)
        return _response.data

    def post_values(
        self, *, request: PostValuesRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> WriteResult:
        """
        Body limit 1 MiB, normalized observation limit 16 KiB; no duplicate JSON keys, trailing documents, or query
        parameters. Every ID must be unique within a batch. Reusing an ID with
        different content rolls back the entire batch. Supply application/json.

        Parameters
        ----------
        request : PostValuesRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WriteResult
            Every observation was an identical replay; original records returned

        Examples
        --------
        import datetime

        from fern import FernApi, Value

        client = FernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )
        client.post_values(
            request=Value(
                id="id",
                sensor_id="sensor_id",
                sensor_type="sensor_type",
                timestamp=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                value=1.1,
                unit="unit",
            ),
        )
        """
        _response = self._raw_client.post_values(request=request, request_options=request_options)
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



    api_key : str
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

    async def list_alert_rules(
        self,
        *,
        after: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AlertRule]:
        """
        Use the final ID as after to retrieve the next page, stopping at an empty array.

        Parameters
        ----------
        after : typing.Optional[str]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AlertRule]
            Rule page

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.list_alert_rules()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_alert_rules(after=after, limit=limit, request_options=request_options)
        return _response.data

    async def create_alert_rule(
        self,
        *,
        id: str,
        sensor_id: str,
        enabled: bool,
        level_warning: float,
        level_critical: float,
        rise_warning: float,
        rise_critical: float,
        rise_period_seconds: int,
        rise_window_seconds: int,
        rise_min_seconds: int,
        level_hysteresis: float,
        rise_hysteresis: float,
        hold_seconds: int,
        stale_seconds: int,
        version: int,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlertRule:
        """
        Parameters
        ----------
        id : str

        sensor_id : str

        enabled : bool

        level_warning : float
            Warning water level in metres

        level_critical : float
            Critical water level in metres

        rise_warning : float
            Warning metres of rise per rise_period_seconds

        rise_critical : float
            Critical metres of rise per rise_period_seconds

        rise_period_seconds : int

        rise_window_seconds : int

        rise_min_seconds : int
            Must be below rise_window_seconds

        level_hysteresis : float

        rise_hysteresis : float

        hold_seconds : int
            Must not exceed stale_seconds

        stale_seconds : int
            Must be at least rise_min_seconds

        version : int
            Zero for create; current version for replacement

        updated_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertRule
            Created, including server-generated version and updated_at

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.create_alert_rule(
                id="id",
                sensor_id="sensor_id",
                enabled=True,
                level_warning=1.1,
                level_critical=1.1,
                rise_warning=1.1,
                rise_critical=1.1,
                rise_period_seconds=1,
                rise_window_seconds=1,
                rise_min_seconds=1,
                level_hysteresis=1.1,
                rise_hysteresis=1.1,
                hold_seconds=1,
                stale_seconds=1,
                version=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_alert_rule(
            id=id,
            sensor_id=sensor_id,
            enabled=enabled,
            level_warning=level_warning,
            level_critical=level_critical,
            rise_warning=rise_warning,
            rise_critical=rise_critical,
            rise_period_seconds=rise_period_seconds,
            rise_window_seconds=rise_window_seconds,
            rise_min_seconds=rise_min_seconds,
            level_hysteresis=level_hysteresis,
            rise_hysteresis=rise_hysteresis,
            hold_seconds=hold_seconds,
            stale_seconds=stale_seconds,
            version=version,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    async def get_alert_rule(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> AlertRule:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertRule
            Current rule

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.get_alert_rule(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_alert_rule(id, request_options=request_options)
        return _response.data

    async def replace_alert_rule(
        self,
        id_: str,
        *,
        id: str,
        sensor_id: str,
        enabled: bool,
        level_warning: float,
        level_critical: float,
        rise_warning: float,
        rise_critical: float,
        rise_period_seconds: int,
        rise_window_seconds: int,
        rise_min_seconds: int,
        level_hysteresis: float,
        rise_hysteresis: float,
        hold_seconds: int,
        stale_seconds: int,
        version: int,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AlertRule:
        """
        ID and sensor_id are immutable. Existing alert conditions are retired and fresh observations are required. Set enabled=false to disable; historical records are preserved.

        Parameters
        ----------
        id_ : str

        id : str

        sensor_id : str

        enabled : bool

        level_warning : float
            Warning water level in metres

        level_critical : float
            Critical water level in metres

        rise_warning : float
            Warning metres of rise per rise_period_seconds

        rise_critical : float
            Critical metres of rise per rise_period_seconds

        rise_period_seconds : int

        rise_window_seconds : int

        rise_min_seconds : int
            Must be below rise_window_seconds

        level_hysteresis : float

        rise_hysteresis : float

        hold_seconds : int
            Must not exceed stale_seconds

        stale_seconds : int
            Must be at least rise_min_seconds

        version : int
            Zero for create; current version for replacement

        updated_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AlertRule
            Updated rule with incremented version

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.replace_alert_rule(
                id_="id",
                id="id",
                sensor_id="sensor_id",
                enabled=True,
                level_warning=1.1,
                level_critical=1.1,
                rise_warning=1.1,
                rise_critical=1.1,
                rise_period_seconds=1,
                rise_window_seconds=1,
                rise_min_seconds=1,
                level_hysteresis=1.1,
                rise_hysteresis=1.1,
                hold_seconds=1,
                stale_seconds=1,
                version=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.replace_alert_rule(
            id_,
            id=id,
            sensor_id=sensor_id,
            enabled=enabled,
            level_warning=level_warning,
            level_critical=level_critical,
            rise_warning=rise_warning,
            rise_critical=rise_critical,
            rise_period_seconds=rise_period_seconds,
            rise_window_seconds=rise_window_seconds,
            rise_min_seconds=rise_min_seconds,
            level_hysteresis=level_hysteresis,
            rise_hysteresis=rise_hysteresis,
            hold_seconds=hold_seconds,
            stale_seconds=stale_seconds,
            version=version,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    async def list_alert_rule_versions(
        self,
        id: str,
        *,
        after: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[typing.Dict[str, typing.Any]]:
        """
        Parameters
        ----------
        id : str

        after : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Dict[str, typing.Any]]
            Version history ordered by version; use final version as next after

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.list_alert_rule_versions(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_alert_rule_versions(
            id, after=after, limit=limit, request_options=request_options
        )
        return _response.data

    async def list_alerts(
        self,
        *,
        after: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        active: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Alert]:
        """
        Parameters
        ----------
        after : typing.Optional[int]

        limit : typing.Optional[int]

        active : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Alert]
            Ordered by ID; use final ID as after for the next page

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.list_alerts()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_alerts(
            after=after, limit=limit, active=active, request_options=request_options
        )
        return _response.data

    async def get_alert(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Alert:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Alert
            Alert occurrence

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.get_alert(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_alert(id, request_options=request_options)
        return _response.data

    async def list_alert_events(
        self,
        id: int,
        *,
        after: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[typing.Dict[str, typing.Any]]:
        """
        Parameters
        ----------
        id : int

        after : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Dict[str, typing.Any]]
            Events ordered by ID; use final ID as next after

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.list_alert_events(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_alert_events(
            id, after=after, limit=limit, request_options=request_options
        )
        return _response.data

    async def acknowledge_alert(
        self, id: int, *, note: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Actor is the authenticated shared alert-admin principal, not an individually identified person.

        Parameters
        ----------
        id : int

        note : typing.Optional[str]
            Maximum 2000 UTF-8 bytes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.acknowledge_alert(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.acknowledge_alert(id, note=note, request_options=request_options)
        return _response.data

    async def get_alerting_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.get_alerting_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_alerting_status(request_options=request_options)
        return _response.data

    async def get_values(
        self,
        *,
        id: typing.Optional[Id] = None,
        after: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WriteResult:
        """
        id cannot be combined with limit or after. Unknown, empty, repeated, or
        malformed query parameters are rejected. Follow Link until absent to
        traverse all values. Pages reflect a live dataset, not a frozen snapshot.

        Parameters
        ----------
        id : typing.Optional[Id]

        after : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WriteResult
            One object with id, otherwise an array (possibly empty)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.get_values()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_values(id=id, after=after, limit=limit, request_options=request_options)
        return _response.data

    async def post_values(
        self, *, request: PostValuesRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> WriteResult:
        """
        Body limit 1 MiB, normalized observation limit 16 KiB; no duplicate JSON keys, trailing documents, or query
        parameters. Every ID must be unique within a batch. Reusing an ID with
        different content rolls back the entire batch. Supply application/json.

        Parameters
        ----------
        request : PostValuesRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WriteResult
            Every observation was an identical replay; original records returned

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi, Value

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.post_values(
                request=Value(
                    id="id",
                    sensor_id="sensor_id",
                    sensor_type="sensor_type",
                    timestamp=datetime.datetime.fromisoformat(
                        "2024-01-15 09:30:00+00:00",
                    ),
                    value=1.1,
                    unit="unit",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_values(request=request, request_options=request_options)
        return _response.data


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
