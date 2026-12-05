

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.sim_event import SimEvent
from .raw_client import AsyncRawStreamsClient, RawStreamsClient
from .types.wait_for_time_response import WaitForTimeResponse


class StreamsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStreamsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStreamsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStreamsClient
        """
        return self._raw_client

    def wait_for_time(
        self, *, until: float, request_options: typing.Optional[RequestOptions] = None
    ) -> WaitForTimeResponse:
        """
        Blocks the request until the simulation's universal time (`ut`) reaches `until`, then
        returns. Useful for "wake me at this burn time" without polling.

        Parameters
        ----------
        until : float
            Target universal sim time, seconds.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WaitForTimeResponse
            The target time was reached.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.streams.wait_for_time(
            until=1.1,
        )
        """
        _response = self._raw_client.wait_for_time(until=until, request_options=request_options)
        return _response.data

    def stream_vessel(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[str]:
        """
        Server-Sent Events; one `data:` line per published frame carrying the compact stream record
        (the HTTP twin of the 9p growing-log `stream` file). The stream pauses while the vessel is
        absent and resumes when it reappears.

        Parameters
        ----------
        id : str
            The stable vehicle id (or `active` for the controlled vessel, where accepted).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[str]
            An `text/event-stream` of `StreamLine` records.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        response = client.streams.stream_vessel(
            id="id",
        )
        for chunk in response:
            yield chunk
        """
        with self._raw_client.stream_vessel(id, request_options=request_options) as r:
            yield from r.data

    def stream_events(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Iterator[SimEvent]:
        """
        Server-Sent Events; one `data:` line per `SimEvent` (situation changes, staging, docking,
        flameouts, battery depletion, …) as they occur. The MQTT twin is the non-retained
        `gatos/events` topic.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[SimEvent]
            An `text/event-stream` of `SimEvent` objects.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        response = client.streams.stream_events()
        for chunk in response:
            yield chunk
        """
        with self._raw_client.stream_events(request_options=request_options) as r:
            yield from r.data


class AsyncStreamsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStreamsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStreamsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStreamsClient
        """
        return self._raw_client

    async def wait_for_time(
        self, *, until: float, request_options: typing.Optional[RequestOptions] = None
    ) -> WaitForTimeResponse:
        """
        Blocks the request until the simulation's universal time (`ut`) reaches `until`, then
        returns. Useful for "wake me at this burn time" without polling.

        Parameters
        ----------
        until : float
            Target universal sim time, seconds.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WaitForTimeResponse
            The target time was reached.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.streams.wait_for_time(
                until=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.wait_for_time(until=until, request_options=request_options)
        return _response.data

    async def stream_vessel(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[str]:
        """
        Server-Sent Events; one `data:` line per published frame carrying the compact stream record
        (the HTTP twin of the 9p growing-log `stream` file). The stream pauses while the vessel is
        absent and resumes when it reappears.

        Parameters
        ----------
        id : str
            The stable vehicle id (or `active` for the controlled vessel, where accepted).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[str]
            An `text/event-stream` of `StreamLine` records.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            response = client.streams.stream_vessel(
                id="id",
            )
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.stream_vessel(id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def stream_events(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[SimEvent]:
        """
        Server-Sent Events; one `data:` line per `SimEvent` (situation changes, staging, docking,
        flameouts, battery depletion, …) as they occur. The MQTT twin is the non-retained
        `gatos/events` topic.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[SimEvent]
            An `text/event-stream` of `SimEvent` objects.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            response = client.streams.stream_events()
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.stream_events(request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk
