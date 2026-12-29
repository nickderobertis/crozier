

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.event_page import EventPage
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

    def events_stream(
        self,
        run_id: str,
        *,
        after: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Server-Sent Events: ``id`` is the event seq; ``event: end`` closes a finished run.

        Parameters
        ----------
        run_id : str

        after : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.events.events_stream(
            run_id="run_id",
        )
        """
        _response = self._raw_client.events_stream(run_id, after=after, request_options=request_options)
        return _response.data

    def events_list(
        self,
        run_id: str,
        *,
        after: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EventPage:
        """
        Parameters
        ----------
        run_id : str

        after : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventPage
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.events.events_list(
            run_id="run_id",
        )
        """
        _response = self._raw_client.events_list(run_id, after=after, limit=limit, request_options=request_options)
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

    async def events_stream(
        self,
        run_id: str,
        *,
        after: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Server-Sent Events: ``id`` is the event seq; ``event: end`` closes a finished run.

        Parameters
        ----------
        run_id : str

        after : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.events.events_stream(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.events_stream(run_id, after=after, request_options=request_options)
        return _response.data

    async def events_list(
        self,
        run_id: str,
        *,
        after: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EventPage:
        """
        Parameters
        ----------
        run_id : str

        after : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EventPage
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.events.events_list(
                run_id="run_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.events_list(
            run_id, after=after, limit=limit, request_options=request_options
        )
        return _response.data
