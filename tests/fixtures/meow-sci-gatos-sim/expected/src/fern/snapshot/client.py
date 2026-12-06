

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.sim_snapshot import SimSnapshot
from ..types.time import Time
from .raw_client import AsyncRawSnapshotClient, RawSnapshotClient


class SnapshotClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSnapshotClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSnapshotClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSnapshotClient
        """
        return self._raw_client

    def get_snapshot(self, *, request_options: typing.Optional[RequestOptions] = None) -> SimSnapshot:
        """
        One self-consistent projection of the entire published frame.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SimSnapshot
            The full snapshot.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.snapshot.get_snapshot()
        """
        _response = self._raw_client.get_snapshot(request_options=request_options)
        return _response.data

    def get_time(self, *, request_options: typing.Optional[RequestOptions] = None) -> Time:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Time
            Time projection.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.snapshot.get_time()
        """
        _response = self._raw_client.get_time(request_options=request_options)
        return _response.data


class AsyncSnapshotClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSnapshotClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSnapshotClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSnapshotClient
        """
        return self._raw_client

    async def get_snapshot(self, *, request_options: typing.Optional[RequestOptions] = None) -> SimSnapshot:
        """
        One self-consistent projection of the entire published frame.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SimSnapshot
            The full snapshot.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.snapshot.get_snapshot()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_snapshot(request_options=request_options)
        return _response.data

    async def get_time(self, *, request_options: typing.Optional[RequestOptions] = None) -> Time:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Time
            Time projection.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.snapshot.get_time()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_time(request_options=request_options)
        return _response.data
