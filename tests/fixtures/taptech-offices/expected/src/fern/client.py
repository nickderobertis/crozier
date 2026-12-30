

import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .environment import FernApiEnvironment
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.office import Office
from .types.office_page import OfficePage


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

    def get_offices(self, *, request_options: typing.Optional[RequestOptions] = None) -> OfficePage:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OfficePage
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_offices()
        """
        _response = self._raw_client.get_offices(request_options=request_options)
        return _response.data

    def create_office(
        self,
        *,
        id: str,
        name: str,
        latitude: float,
        longitude: float,
        address: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        zip: typing.Optional[str] = OMIT,
        open: typing.Optional[str] = OMIT,
        close: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Office:
        """
        Parameters
        ----------
        id : str
            The unique identifier of the office.

        name : str
            The name of the office.

        latitude : float
            The latitude coordinate of the office location.

        longitude : float
            The longitude coordinate of the office location.

        address : typing.Optional[str]
            The address of the office.

        city : typing.Optional[str]
            The city where the office is located.

        state : typing.Optional[str]
            The state where the office is located.

        zip : typing.Optional[str]
            The ZIP code of the office location.

        open : typing.Optional[str]
            The opening time of the office.

        close : typing.Optional[str]
            The closing time of the office.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Office
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.create_office(
            id="id",
            name="name",
            latitude=1.1,
            longitude=1.1,
        )
        """
        _response = self._raw_client.create_office(
            id=id,
            name=name,
            latitude=latitude,
            longitude=longitude,
            address=address,
            city=city,
            state=state,
            zip=zip,
            open=open,
            close=close,
            request_options=request_options,
        )
        return _response.data

    def get_office_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Office:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Office
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.get_office_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_office_by_id(id, request_options=request_options)
        return _response.data

    def update_office_by_id(
        self,
        id_: str,
        *,
        id: str,
        name: str,
        latitude: float,
        longitude: float,
        address: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        zip: typing.Optional[str] = OMIT,
        open: typing.Optional[str] = OMIT,
        close: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Office:
        """
        Parameters
        ----------
        id_ : str

        id : str
            The unique identifier of the office.

        name : str
            The name of the office.

        latitude : float
            The latitude coordinate of the office location.

        longitude : float
            The longitude coordinate of the office location.

        address : typing.Optional[str]
            The address of the office.

        city : typing.Optional[str]
            The city where the office is located.

        state : typing.Optional[str]
            The state where the office is located.

        zip : typing.Optional[str]
            The ZIP code of the office location.

        open : typing.Optional[str]
            The opening time of the office.

        close : typing.Optional[str]
            The closing time of the office.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Office
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.update_office_by_id(
            id_="id",
            id="id",
            name="name",
            latitude=1.1,
            longitude=1.1,
        )
        """
        _response = self._raw_client.update_office_by_id(
            id_,
            id=id,
            name=name,
            latitude=latitude,
            longitude=longitude,
            address=address,
            city=city,
            state=state,
            zip=zip,
            open=open,
            close=close,
            request_options=request_options,
        )
        return _response.data

    def delete_office_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.delete_office_by_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_office_by_id(id, request_options=request_options)
        return _response.data

    def find_offices(
        self, *, latitude: float, longitude: float, request_options: typing.Optional[RequestOptions] = None
    ) -> OfficePage:
        """
        Parameters
        ----------
        latitude : float

        longitude : float

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OfficePage
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.find_offices(
            latitude=1.1,
            longitude=1.1,
        )
        """
        _response = self._raw_client.find_offices(
            latitude=latitude, longitude=longitude, request_options=request_options
        )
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

    async def get_offices(self, *, request_options: typing.Optional[RequestOptions] = None) -> OfficePage:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OfficePage
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_offices()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_offices(request_options=request_options)
        return _response.data

    async def create_office(
        self,
        *,
        id: str,
        name: str,
        latitude: float,
        longitude: float,
        address: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        zip: typing.Optional[str] = OMIT,
        open: typing.Optional[str] = OMIT,
        close: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Office:
        """
        Parameters
        ----------
        id : str
            The unique identifier of the office.

        name : str
            The name of the office.

        latitude : float
            The latitude coordinate of the office location.

        longitude : float
            The longitude coordinate of the office location.

        address : typing.Optional[str]
            The address of the office.

        city : typing.Optional[str]
            The city where the office is located.

        state : typing.Optional[str]
            The state where the office is located.

        zip : typing.Optional[str]
            The ZIP code of the office location.

        open : typing.Optional[str]
            The opening time of the office.

        close : typing.Optional[str]
            The closing time of the office.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Office
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.create_office(
                id="id",
                name="name",
                latitude=1.1,
                longitude=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_office(
            id=id,
            name=name,
            latitude=latitude,
            longitude=longitude,
            address=address,
            city=city,
            state=state,
            zip=zip,
            open=open,
            close=close,
            request_options=request_options,
        )
        return _response.data

    async def get_office_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Office:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Office
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.get_office_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_office_by_id(id, request_options=request_options)
        return _response.data

    async def update_office_by_id(
        self,
        id_: str,
        *,
        id: str,
        name: str,
        latitude: float,
        longitude: float,
        address: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        zip: typing.Optional[str] = OMIT,
        open: typing.Optional[str] = OMIT,
        close: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Office:
        """
        Parameters
        ----------
        id_ : str

        id : str
            The unique identifier of the office.

        name : str
            The name of the office.

        latitude : float
            The latitude coordinate of the office location.

        longitude : float
            The longitude coordinate of the office location.

        address : typing.Optional[str]
            The address of the office.

        city : typing.Optional[str]
            The city where the office is located.

        state : typing.Optional[str]
            The state where the office is located.

        zip : typing.Optional[str]
            The ZIP code of the office location.

        open : typing.Optional[str]
            The opening time of the office.

        close : typing.Optional[str]
            The closing time of the office.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Office
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.update_office_by_id(
                id_="id",
                id="id",
                name="name",
                latitude=1.1,
                longitude=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_office_by_id(
            id_,
            id=id,
            name=name,
            latitude=latitude,
            longitude=longitude,
            address=address,
            city=city,
            state=state,
            zip=zip,
            open=open,
            close=close,
            request_options=request_options,
        )
        return _response.data

    async def delete_office_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.delete_office_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_office_by_id(id, request_options=request_options)
        return _response.data

    async def find_offices(
        self, *, latitude: float, longitude: float, request_options: typing.Optional[RequestOptions] = None
    ) -> OfficePage:
        """
        Parameters
        ----------
        latitude : float

        longitude : float

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OfficePage
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.find_offices(
                latitude=1.1,
                longitude=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_offices(
            latitude=latitude, longitude=longitude, request_options=request_options
        )
        return _response.data


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
