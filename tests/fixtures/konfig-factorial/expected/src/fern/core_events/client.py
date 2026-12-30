

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.event import Event
from .raw_client import AsyncRawCoreEventsClient, RawCoreEventsClient


class CoreEventsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCoreEventsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCoreEventsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCoreEventsClient
        """
        return self._raw_client

    def get_triggered_events(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Event]:
        """
        Get triggered events

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Event]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_events.get_triggered_events()
        """
        _response = self._raw_client.get_triggered_events(request_options=request_options)
        return _response.data


class AsyncCoreEventsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCoreEventsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCoreEventsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCoreEventsClient
        """
        return self._raw_client

    async def get_triggered_events(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Event]:
        """
        Get triggered events

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Event]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_events.get_triggered_events()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_triggered_events(request_options=request_options)
        return _response.data
