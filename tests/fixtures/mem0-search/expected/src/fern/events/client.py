

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawEventsClient, RawEventsClient


class EventsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEventsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEventsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEventsClient
        """
        return self._raw_client

    def list(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        This endpoint returns a paginated list of events associated with the authenticated user.
        You can filter the events by event type, start date, and end date.

        Query Parameters:
        - event_type: Filter by event type (ADD or SEARCH)
        - start_date: Filter events after this date (format: YYYY-MM-DD)
        - end_date: Filter events before this date (format: YYYY-MM-DD)
        - page: Page number for pagination
        - page_size: Number of items per page (default: 50, max: 100)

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
        )
        client.events.list()
        """
        _response = self._raw_client.list(request_options=request_options)
        return _response.data


class AsyncEventsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEventsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEventsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEventsClient
        """
        return self._raw_client

    async def list(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        This endpoint returns a paginated list of events associated with the authenticated user.
        You can filter the events by event type, start date, and end date.

        Query Parameters:
        - event_type: Filter by event type (ADD or SEARCH)
        - start_date: Filter events after this date (format: YYYY-MM-DD)
        - end_date: Filter events before this date (format: YYYY-MM-DD)
        - page: Page number for pagination
        - page_size: Number of items per page (default: 50, max: 100)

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
        )


        async def main() -> None:
            await client.events.list()


        asyncio.run(main())
        """
        _response = await self._raw_client.list(request_options=request_options)
        return _response.data
