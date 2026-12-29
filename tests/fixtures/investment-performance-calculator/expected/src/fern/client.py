

from __future__ import annotations

import datetime as dt
import typing

import httpx
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.logging import LogConfig, Logger
from .core.request_options import RequestOptions
from .environment import FernApiEnvironment
from .raw_client import AsyncRawFernApi, RawFernApi
from .types.batch_calculation_response import BatchCalculationResponse
from .types.calculate_performance_response import CalculatePerformanceResponse
from .types.get_portfolios_id_response import GetPortfoliosIdResponse
from .types.paginated_response import PaginatedResponse
from .types.post_portfolios_response import PostPortfoliosResponse
from .types.put_portfolios_id_response import PutPortfoliosIdResponse
from .types.update_portfolio_request_status import UpdatePortfolioRequestStatus

if typing.TYPE_CHECKING:
    from .items.client import AsyncItemsClient, ItemsClient
    from .performance.client import AsyncPerformanceClient, PerformanceClient
    from .portfolios.client import AsyncPortfoliosClient, PortfoliosClient
    from .transactions.client import AsyncTransactionsClient, TransactionsClient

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
        self._raw_client = RawFernApi(client_wrapper=self._client_wrapper)
        self._portfolios: typing.Optional[PortfoliosClient] = None
        self._items: typing.Optional[ItemsClient] = None
        self._transactions: typing.Optional[TransactionsClient] = None
        self._performance: typing.Optional[PerformanceClient] = None

    @property
    def with_raw_response(self) -> RawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFernApi
        """
        return self._raw_client

    def list_portfolios(
        self,
        *,
        client_id: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        next_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedResponse:
        """
        Returns a list of portfolios

        Parameters
        ----------
        client_id : typing.Optional[str]
            Filter by client ID

        limit : typing.Optional[int]
            Maximum number of items to return

        next_token : typing.Optional[str]
            Token for retrieving the next page of results

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedResponse
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.list_portfolios()
        """
        _response = self._raw_client.list_portfolios(
            client_id=client_id, limit=limit, next_token=next_token, request_options=request_options
        )
        return _response.data

    def create_a_portfolio(
        self,
        *,
        name: str,
        client_id: str,
        inception_date: dt.date,
        benchmark_id: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostPortfoliosResponse:
        """
        Creates a new portfolio

        Parameters
        ----------
        name : str
            Portfolio name

        client_id : str
            Client ID

        inception_date : dt.date
            Portfolio inception date

        benchmark_id : typing.Optional[str]
            Portfolio benchmark ID

        metadata : typing.Optional[typing.Dict[str, str]]
            Additional portfolio metadata

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostPortfoliosResponse
            Portfolio created

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.create_a_portfolio(
            name="name",
            client_id="client_id",
            inception_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
        )
        """
        _response = self._raw_client.create_a_portfolio(
            name=name,
            client_id=client_id,
            inception_date=inception_date,
            benchmark_id=benchmark_id,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    def get_a_portfolio(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetPortfoliosIdResponse:
        """
        Returns a portfolio by ID

        Parameters
        ----------
        id : str
            Portfolio ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPortfoliosIdResponse
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.get_a_portfolio(
            id="id",
        )
        """
        _response = self._raw_client.get_a_portfolio(id, request_options=request_options)
        return _response.data

    def update_a_portfolio(
        self,
        id: str,
        *,
        name: str,
        status: UpdatePortfolioRequestStatus,
        benchmark_id: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutPortfoliosIdResponse:
        """
        Updates an existing portfolio

        Parameters
        ----------
        id : str
            Portfolio ID

        name : str
            Portfolio name

        status : UpdatePortfolioRequestStatus
            Portfolio status

        benchmark_id : typing.Optional[str]
            Portfolio benchmark ID

        metadata : typing.Optional[typing.Dict[str, str]]
            Additional portfolio metadata

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutPortfoliosIdResponse
            Portfolio updated

        Examples
        --------
        from fern import FernApi, UpdatePortfolioRequestStatus

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.update_a_portfolio(
            id="id",
            name="name",
            status=UpdatePortfolioRequestStatus.ACTIVE,
        )
        """
        _response = self._raw_client.update_a_portfolio(
            id, name=name, status=status, benchmark_id=benchmark_id, metadata=metadata, request_options=request_options
        )
        return _response.data

    def calculate_performance(
        self,
        *,
        portfolio_id: str,
        start_date: dt.date,
        end_date: dt.date,
        benchmark_id: typing.Optional[str] = OMIT,
        include_details: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CalculatePerformanceResponse:
        """
        Calculates performance metrics for a portfolio

        Parameters
        ----------
        portfolio_id : str
            Portfolio ID

        start_date : dt.date
            Start date

        end_date : dt.date
            End date

        benchmark_id : typing.Optional[str]
            Benchmark ID

        include_details : typing.Optional[bool]
            Include details flag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CalculatePerformanceResponse
            Successful operation

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.calculate_performance(
            portfolio_id="portfolio_id",
            start_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
            end_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
        )
        """
        _response = self._raw_client.calculate_performance(
            portfolio_id=portfolio_id,
            start_date=start_date,
            end_date=end_date,
            benchmark_id=benchmark_id,
            include_details=include_details,
            request_options=request_options,
        )
        return _response.data

    def batch_calculate_performance_metrics(
        self,
        *,
        portfolio_ids: typing.Sequence[str],
        start_date: dt.date,
        end_date: dt.date,
        include_details: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BatchCalculationResponse:
        """
        Calculate performance metrics for multiple portfolios

        Parameters
        ----------
        portfolio_ids : typing.Sequence[str]
            List of portfolio IDs to calculate

        start_date : dt.date
            Start date for calculation

        end_date : dt.date
            End date for calculation

        include_details : typing.Optional[bool]
            Whether to include detailed results

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchCalculationResponse
            Successful operation

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.batch_calculate_performance_metrics(
            portfolio_ids=["portfolio_ids"],
            start_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
            end_date=datetime.date.fromisoformat(
                "2023-01-15",
            ),
        )
        """
        _response = self._raw_client.batch_calculate_performance_metrics(
            portfolio_ids=portfolio_ids,
            start_date=start_date,
            end_date=end_date,
            include_details=include_details,
            request_options=request_options,
        )
        return _response.data

    @property
    def portfolios(self):
        if self._portfolios is None:
            from .portfolios.client import PortfoliosClient

            self._portfolios = PortfoliosClient(client_wrapper=self._client_wrapper)
        return self._portfolios

    @property
    def items(self):
        if self._items is None:
            from .items.client import ItemsClient

            self._items = ItemsClient(client_wrapper=self._client_wrapper)
        return self._items

    @property
    def transactions(self):
        if self._transactions is None:
            from .transactions.client import TransactionsClient

            self._transactions = TransactionsClient(client_wrapper=self._client_wrapper)
        return self._transactions

    @property
    def performance(self):
        if self._performance is None:
            from .performance.client import PerformanceClient

            self._performance = PerformanceClient(client_wrapper=self._client_wrapper)
        return self._performance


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
        self._raw_client = AsyncRawFernApi(client_wrapper=self._client_wrapper)
        self._portfolios: typing.Optional[AsyncPortfoliosClient] = None
        self._items: typing.Optional[AsyncItemsClient] = None
        self._transactions: typing.Optional[AsyncTransactionsClient] = None
        self._performance: typing.Optional[AsyncPerformanceClient] = None

    @property
    def with_raw_response(self) -> AsyncRawFernApi:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFernApi
        """
        return self._raw_client

    async def list_portfolios(
        self,
        *,
        client_id: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        next_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedResponse:
        """
        Returns a list of portfolios

        Parameters
        ----------
        client_id : typing.Optional[str]
            Filter by client ID

        limit : typing.Optional[int]
            Maximum number of items to return

        next_token : typing.Optional[str]
            Token for retrieving the next page of results

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedResponse
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.list_portfolios()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_portfolios(
            client_id=client_id, limit=limit, next_token=next_token, request_options=request_options
        )
        return _response.data

    async def create_a_portfolio(
        self,
        *,
        name: str,
        client_id: str,
        inception_date: dt.date,
        benchmark_id: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostPortfoliosResponse:
        """
        Creates a new portfolio

        Parameters
        ----------
        name : str
            Portfolio name

        client_id : str
            Client ID

        inception_date : dt.date
            Portfolio inception date

        benchmark_id : typing.Optional[str]
            Portfolio benchmark ID

        metadata : typing.Optional[typing.Dict[str, str]]
            Additional portfolio metadata

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostPortfoliosResponse
            Portfolio created

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.create_a_portfolio(
                name="name",
                client_id="client_id",
                inception_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_portfolio(
            name=name,
            client_id=client_id,
            inception_date=inception_date,
            benchmark_id=benchmark_id,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    async def get_a_portfolio(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetPortfoliosIdResponse:
        """
        Returns a portfolio by ID

        Parameters
        ----------
        id : str
            Portfolio ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPortfoliosIdResponse
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.get_a_portfolio(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_portfolio(id, request_options=request_options)
        return _response.data

    async def update_a_portfolio(
        self,
        id: str,
        *,
        name: str,
        status: UpdatePortfolioRequestStatus,
        benchmark_id: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutPortfoliosIdResponse:
        """
        Updates an existing portfolio

        Parameters
        ----------
        id : str
            Portfolio ID

        name : str
            Portfolio name

        status : UpdatePortfolioRequestStatus
            Portfolio status

        benchmark_id : typing.Optional[str]
            Portfolio benchmark ID

        metadata : typing.Optional[typing.Dict[str, str]]
            Additional portfolio metadata

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutPortfoliosIdResponse
            Portfolio updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, UpdatePortfolioRequestStatus

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.update_a_portfolio(
                id="id",
                name="name",
                status=UpdatePortfolioRequestStatus.ACTIVE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_portfolio(
            id, name=name, status=status, benchmark_id=benchmark_id, metadata=metadata, request_options=request_options
        )
        return _response.data

    async def calculate_performance(
        self,
        *,
        portfolio_id: str,
        start_date: dt.date,
        end_date: dt.date,
        benchmark_id: typing.Optional[str] = OMIT,
        include_details: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CalculatePerformanceResponse:
        """
        Calculates performance metrics for a portfolio

        Parameters
        ----------
        portfolio_id : str
            Portfolio ID

        start_date : dt.date
            Start date

        end_date : dt.date
            End date

        benchmark_id : typing.Optional[str]
            Benchmark ID

        include_details : typing.Optional[bool]
            Include details flag

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CalculatePerformanceResponse
            Successful operation

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.calculate_performance(
                portfolio_id="portfolio_id",
                start_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
                end_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.calculate_performance(
            portfolio_id=portfolio_id,
            start_date=start_date,
            end_date=end_date,
            benchmark_id=benchmark_id,
            include_details=include_details,
            request_options=request_options,
        )
        return _response.data

    async def batch_calculate_performance_metrics(
        self,
        *,
        portfolio_ids: typing.Sequence[str],
        start_date: dt.date,
        end_date: dt.date,
        include_details: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BatchCalculationResponse:
        """
        Calculate performance metrics for multiple portfolios

        Parameters
        ----------
        portfolio_ids : typing.Sequence[str]
            List of portfolio IDs to calculate

        start_date : dt.date
            Start date for calculation

        end_date : dt.date
            End date for calculation

        include_details : typing.Optional[bool]
            Whether to include detailed results

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchCalculationResponse
            Successful operation

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.batch_calculate_performance_metrics(
                portfolio_ids=["portfolio_ids"],
                start_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
                end_date=datetime.date.fromisoformat(
                    "2023-01-15",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.batch_calculate_performance_metrics(
            portfolio_ids=portfolio_ids,
            start_date=start_date,
            end_date=end_date,
            include_details=include_details,
            request_options=request_options,
        )
        return _response.data

    @property
    def portfolios(self):
        if self._portfolios is None:
            from .portfolios.client import AsyncPortfoliosClient

            self._portfolios = AsyncPortfoliosClient(client_wrapper=self._client_wrapper)
        return self._portfolios

    @property
    def items(self):
        if self._items is None:
            from .items.client import AsyncItemsClient

            self._items = AsyncItemsClient(client_wrapper=self._client_wrapper)
        return self._items

    @property
    def transactions(self):
        if self._transactions is None:
            from .transactions.client import AsyncTransactionsClient

            self._transactions = AsyncTransactionsClient(client_wrapper=self._client_wrapper)
        return self._transactions

    @property
    def performance(self):
        if self._performance is None:
            from .performance.client import AsyncPerformanceClient

            self._performance = AsyncPerformanceClient(client_wrapper=self._client_wrapper)
        return self._performance


def _get_base_url(*, base_url: typing.Optional[str] = None, environment: FernApiEnvironment) -> str:
    if base_url is not None:
        return base_url
    elif environment is not None:
        return environment.value
    else:
        raise Exception("Please pass in either base_url or environment to construct the client")
