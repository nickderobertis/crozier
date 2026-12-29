

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.execution_response import ExecutionResponse
from .raw_client import AsyncRawHistoryClient, RawHistoryClient
from .types.get_api_history_v3account_log_request_sort import GetApiHistoryV3AccountLogRequestSort
from .types.get_api_history_v3account_log_response import GetApiHistoryV3AccountLogResponse
from .types.get_api_history_v3executions_request_sort import GetApiHistoryV3ExecutionsRequestSort
from .types.get_api_history_v3market_tradeable_executions_request_sort import (
    GetApiHistoryV3MarketTradeableExecutionsRequestSort,
)
from .types.get_api_history_v3market_tradeable_orders_request_sort import (
    GetApiHistoryV3MarketTradeableOrdersRequestSort,
)
from .types.get_api_history_v3market_tradeable_price_request_sort import GetApiHistoryV3MarketTradeablePriceRequestSort
from .types.get_api_history_v3orders_request_sort import GetApiHistoryV3OrdersRequestSort
from .types.get_api_history_v3triggers_request_sort import GetApiHistoryV3TriggersRequestSort


class HistoryClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawHistoryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawHistoryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawHistoryClient
        """
        return self._raw_client

    def get_execution_events_account_history(
        self,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3ExecutionsRequestSort] = None,
        continuation_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        tradeable: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExecutionResponse:
        """
        Lists executions/trades for authenticated account.

        Parameters
        ----------
        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3ExecutionsRequestSort]
            Determines the order of events in the response.

        continuation_token : typing.Optional[str]
            Continuation token from the Next-Continuation-Token header used to continue listing events.

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        tradeable : typing.Optional[str]
            If present, events of other tradeables are filtered out.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExecutionResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.history.get_execution_events_account_history(
            since=1609459200000,
            before=1612137600000,
            continuation_token="eyJjb250aW51YXRpb25fdG9rZW4iOiAiMTIzIn0=",
            count=100,
            tradeable="BTC-USD",
        )
        """
        _response = self._raw_client.get_execution_events_account_history(
            since=since,
            before=before,
            sort=sort,
            continuation_token=continuation_token,
            count=count,
            tradeable=tradeable,
            request_options=request_options,
        )
        return _response.data

    def get_order_events_account_history(
        self,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3OrdersRequestSort] = None,
        continuation_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        tradeable: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExecutionResponse:
        """
        Parameters
        ----------
        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3OrdersRequestSort]
            Determines the order of events in the response.

        continuation_token : typing.Optional[str]
            Continuation token from the Next-Continuation-Token header used to continue listing events.

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        tradeable : typing.Optional[str]
            If present, events of other tradeables are filtered out.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExecutionResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.history.get_order_events_account_history(
            since=1609459200000,
            before=1612137600000,
            continuation_token="eyJjb250aW51YXRpb25fdG9rZW4iOiAiMTIzIn0=",
            count=100,
            tradeable="BTC-USD",
        )
        """
        _response = self._raw_client.get_order_events_account_history(
            since=since,
            before=before,
            sort=sort,
            continuation_token=continuation_token,
            count=count,
            tradeable=tradeable,
            request_options=request_options,
        )
        return _response.data

    def get_trigger_events_account_history(
        self,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3TriggersRequestSort] = None,
        continuation_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        tradeable: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExecutionResponse:
        """
        Parameters
        ----------
        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3TriggersRequestSort]
            Determines the order of events in the response.

        continuation_token : typing.Optional[str]
            Continuation token from the Next-Continuation-Token header used to continue listing events.

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        tradeable : typing.Optional[str]
            If present, events of other tradeables are filtered out.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExecutionResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.history.get_trigger_events_account_history(
            since=1609459200000,
            before=1612137600000,
            continuation_token="eyJjb250aW51YXRpb25fdG9rZW4iOiAiMTIzIn0=",
            count=100,
            tradeable="BTC-USD",
        )
        """
        _response = self._raw_client.get_trigger_events_account_history(
            since=since,
            before=before,
            sort=sort,
            continuation_token=continuation_token,
            count=count,
            tradeable=tradeable,
            request_options=request_options,
        )
        return _response.data

    def get_account_logs_account_history(
        self,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3AccountLogRequestSort] = None,
        info: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiHistoryV3AccountLogResponse:
        """
        Lists account log entries, paged by timestamp or by ID.<br>To request entries by time range, use the since and before parameters. To request entries by ID range, use the from and to parameters. Any combination of since, before, from and to can be used to restrict the requested range of entries.

        Parameters
        ----------
        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3AccountLogRequestSort]
            Determines the order of events in the response.

        info : typing.Optional[str]

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiHistoryV3AccountLogResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.history.get_account_logs_account_history(
            since=1609459200000,
            before=1612137600000,
            count=100,
        )
        """
        _response = self._raw_client.get_account_logs_account_history(
            since=since, before=before, sort=sort, info=info, count=count, request_options=request_options
        )
        return _response.data

    def get_account_logs_csv_account_history(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Lists recent account log entries in CSV format.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.history.get_account_logs_csv_account_history()
        """
        _response = self._raw_client.get_account_logs_csv_account_history(request_options=request_options)
        return _response.data

    def get_public_execution_events_market_history(
        self,
        tradeable: str,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3MarketTradeableExecutionsRequestSort] = None,
        continution_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExecutionResponse:
        """
        Parameters
        ----------
        tradeable : str

        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3MarketTradeableExecutionsRequestSort]
            Determines the order of events in the response.

        continution_token : typing.Optional[str]

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExecutionResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.history.get_public_execution_events_market_history(
            tradeable="tradeable",
            since=1609459200000,
            before=1612137600000,
            count=100,
        )
        """
        _response = self._raw_client.get_public_execution_events_market_history(
            tradeable,
            since=since,
            before=before,
            sort=sort,
            continution_token=continution_token,
            count=count,
            request_options=request_options,
        )
        return _response.data

    def lists_order_events_for_a_market_market_history(
        self,
        tradeable: str,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3MarketTradeableOrdersRequestSort] = None,
        continution_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExecutionResponse:
        """
        Parameters
        ----------
        tradeable : str

        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3MarketTradeableOrdersRequestSort]
            Determines the order of events in the response.

        continution_token : typing.Optional[str]

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExecutionResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.history.lists_order_events_for_a_market_market_history(
            tradeable="tradeable",
            since=1609459200000,
            before=1612137600000,
            count=100,
        )
        """
        _response = self._raw_client.lists_order_events_for_a_market_market_history(
            tradeable,
            since=since,
            before=before,
            sort=sort,
            continution_token=continution_token,
            count=count,
            request_options=request_options,
        )
        return _response.data

    def lists_price_events_for_a_market_market_history(
        self,
        tradeable: str,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3MarketTradeablePriceRequestSort] = None,
        continution_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExecutionResponse:
        """
        Parameters
        ----------
        tradeable : str

        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3MarketTradeablePriceRequestSort]
            Determines the order of events in the response.

        continution_token : typing.Optional[str]

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExecutionResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.history.lists_price_events_for_a_market_market_history(
            tradeable="tradeable",
            since=1609459200000,
            before=1612137600000,
            count=100,
        )
        """
        _response = self._raw_client.lists_price_events_for_a_market_market_history(
            tradeable,
            since=since,
            before=before,
            sort=sort,
            continution_token=continution_token,
            count=count,
            request_options=request_options,
        )
        return _response.data


class AsyncHistoryClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawHistoryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawHistoryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawHistoryClient
        """
        return self._raw_client

    async def get_execution_events_account_history(
        self,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3ExecutionsRequestSort] = None,
        continuation_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        tradeable: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExecutionResponse:
        """
        Lists executions/trades for authenticated account.

        Parameters
        ----------
        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3ExecutionsRequestSort]
            Determines the order of events in the response.

        continuation_token : typing.Optional[str]
            Continuation token from the Next-Continuation-Token header used to continue listing events.

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        tradeable : typing.Optional[str]
            If present, events of other tradeables are filtered out.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExecutionResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.history.get_execution_events_account_history(
                since=1609459200000,
                before=1612137600000,
                continuation_token="eyJjb250aW51YXRpb25fdG9rZW4iOiAiMTIzIn0=",
                count=100,
                tradeable="BTC-USD",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_execution_events_account_history(
            since=since,
            before=before,
            sort=sort,
            continuation_token=continuation_token,
            count=count,
            tradeable=tradeable,
            request_options=request_options,
        )
        return _response.data

    async def get_order_events_account_history(
        self,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3OrdersRequestSort] = None,
        continuation_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        tradeable: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExecutionResponse:
        """
        Parameters
        ----------
        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3OrdersRequestSort]
            Determines the order of events in the response.

        continuation_token : typing.Optional[str]
            Continuation token from the Next-Continuation-Token header used to continue listing events.

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        tradeable : typing.Optional[str]
            If present, events of other tradeables are filtered out.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExecutionResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.history.get_order_events_account_history(
                since=1609459200000,
                before=1612137600000,
                continuation_token="eyJjb250aW51YXRpb25fdG9rZW4iOiAiMTIzIn0=",
                count=100,
                tradeable="BTC-USD",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_order_events_account_history(
            since=since,
            before=before,
            sort=sort,
            continuation_token=continuation_token,
            count=count,
            tradeable=tradeable,
            request_options=request_options,
        )
        return _response.data

    async def get_trigger_events_account_history(
        self,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3TriggersRequestSort] = None,
        continuation_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        tradeable: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExecutionResponse:
        """
        Parameters
        ----------
        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3TriggersRequestSort]
            Determines the order of events in the response.

        continuation_token : typing.Optional[str]
            Continuation token from the Next-Continuation-Token header used to continue listing events.

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        tradeable : typing.Optional[str]
            If present, events of other tradeables are filtered out.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExecutionResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.history.get_trigger_events_account_history(
                since=1609459200000,
                before=1612137600000,
                continuation_token="eyJjb250aW51YXRpb25fdG9rZW4iOiAiMTIzIn0=",
                count=100,
                tradeable="BTC-USD",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_trigger_events_account_history(
            since=since,
            before=before,
            sort=sort,
            continuation_token=continuation_token,
            count=count,
            tradeable=tradeable,
            request_options=request_options,
        )
        return _response.data

    async def get_account_logs_account_history(
        self,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3AccountLogRequestSort] = None,
        info: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiHistoryV3AccountLogResponse:
        """
        Lists account log entries, paged by timestamp or by ID.<br>To request entries by time range, use the since and before parameters. To request entries by ID range, use the from and to parameters. Any combination of since, before, from and to can be used to restrict the requested range of entries.

        Parameters
        ----------
        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3AccountLogRequestSort]
            Determines the order of events in the response.

        info : typing.Optional[str]

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiHistoryV3AccountLogResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.history.get_account_logs_account_history(
                since=1609459200000,
                before=1612137600000,
                count=100,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_account_logs_account_history(
            since=since, before=before, sort=sort, info=info, count=count, request_options=request_options
        )
        return _response.data

    async def get_account_logs_csv_account_history(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Lists recent account log entries in CSV format.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.history.get_account_logs_csv_account_history()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_account_logs_csv_account_history(request_options=request_options)
        return _response.data

    async def get_public_execution_events_market_history(
        self,
        tradeable: str,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3MarketTradeableExecutionsRequestSort] = None,
        continution_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExecutionResponse:
        """
        Parameters
        ----------
        tradeable : str

        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3MarketTradeableExecutionsRequestSort]
            Determines the order of events in the response.

        continution_token : typing.Optional[str]

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExecutionResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.history.get_public_execution_events_market_history(
                tradeable="tradeable",
                since=1609459200000,
                before=1612137600000,
                count=100,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_public_execution_events_market_history(
            tradeable,
            since=since,
            before=before,
            sort=sort,
            continution_token=continution_token,
            count=count,
            request_options=request_options,
        )
        return _response.data

    async def lists_order_events_for_a_market_market_history(
        self,
        tradeable: str,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3MarketTradeableOrdersRequestSort] = None,
        continution_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExecutionResponse:
        """
        Parameters
        ----------
        tradeable : str

        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3MarketTradeableOrdersRequestSort]
            Determines the order of events in the response.

        continution_token : typing.Optional[str]

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExecutionResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.history.lists_order_events_for_a_market_market_history(
                tradeable="tradeable",
                since=1609459200000,
                before=1612137600000,
                count=100,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.lists_order_events_for_a_market_market_history(
            tradeable,
            since=since,
            before=before,
            sort=sort,
            continution_token=continution_token,
            count=count,
            request_options=request_options,
        )
        return _response.data

    async def lists_price_events_for_a_market_market_history(
        self,
        tradeable: str,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3MarketTradeablePriceRequestSort] = None,
        continution_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExecutionResponse:
        """
        Parameters
        ----------
        tradeable : str

        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3MarketTradeablePriceRequestSort]
            Determines the order of events in the response.

        continution_token : typing.Optional[str]

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExecutionResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.history.lists_price_events_for_a_market_market_history(
                tradeable="tradeable",
                since=1609459200000,
                before=1612137600000,
                count=100,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.lists_price_events_for_a_market_market_history(
            tradeable,
            since=since,
            before=before,
            sort=sort,
            continution_token=continution_token,
            count=count,
            request_options=request_options,
        )
        return _response.data
