

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawWatchPartyClient, RawWatchPartyClient
from .types.watch_party_create_response import WatchPartyCreateResponse
from .types.watch_party_info_response import WatchPartyInfoResponse


class WatchPartyClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWatchPartyClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWatchPartyClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWatchPartyClient
        """
        return self._raw_client

    def create(self, *, request_options: typing.Optional[RequestOptions] = None) -> WatchPartyCreateResponse:
        """
        The room expires five minutes after the last member leaves.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WatchPartyCreateResponse
            Room id

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.watch_party.create()
        """
        _response = self._raw_client.create(request_options=request_options)
        return _response.data

    def info(self, room_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> WatchPartyInfoResponse:
        """
        Parameters
        ----------
        room_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WatchPartyInfoResponse
            Room

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.watch_party.info(
            room_id="roomId",
        )
        """
        _response = self._raw_client.info(room_id, request_options=request_options)
        return _response.data


class AsyncWatchPartyClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWatchPartyClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWatchPartyClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWatchPartyClient
        """
        return self._raw_client

    async def create(self, *, request_options: typing.Optional[RequestOptions] = None) -> WatchPartyCreateResponse:
        """
        The room expires five minutes after the last member leaves.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WatchPartyCreateResponse
            Room id

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.watch_party.create()


        asyncio.run(main())
        """
        _response = await self._raw_client.create(request_options=request_options)
        return _response.data

    async def info(
        self, room_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WatchPartyInfoResponse:
        """
        Parameters
        ----------
        room_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WatchPartyInfoResponse
            Room

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.watch_party.info(
                room_id="roomId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.info(room_id, request_options=request_options)
        return _response.data
