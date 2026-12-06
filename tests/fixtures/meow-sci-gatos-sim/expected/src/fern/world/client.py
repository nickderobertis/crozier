

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.body_snapshot import BodySnapshot
from ..types.system_snapshot import SystemSnapshot
from .raw_client import AsyncRawWorldClient, RawWorldClient


class WorldClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWorldClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWorldClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWorldClient
        """
        return self._raw_client

    def get_system(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Optional[SystemSnapshot]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[SystemSnapshot]
            System summary (may be null before first sample).

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.world.get_system()
        """
        _response = self._raw_client.get_system(request_options=request_options)
        return _response.data

    def list_bodies(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[BodySnapshot]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BodySnapshot]
            Body catalog.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.world.list_bodies()
        """
        _response = self._raw_client.list_bodies(request_options=request_options)
        return _response.data

    def get_body(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> BodySnapshot:
        """
        Parameters
        ----------
        id : str
            The celestial body id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BodySnapshot
            One body.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.world.get_body(
            id="id",
        )
        """
        _response = self._raw_client.get_body(id, request_options=request_options)
        return _response.data


class AsyncWorldClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWorldClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWorldClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWorldClient
        """
        return self._raw_client

    async def get_system(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Optional[SystemSnapshot]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[SystemSnapshot]
            System summary (may be null before first sample).

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.world.get_system()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_system(request_options=request_options)
        return _response.data

    async def list_bodies(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[BodySnapshot]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[BodySnapshot]
            Body catalog.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.world.list_bodies()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_bodies(request_options=request_options)
        return _response.data

    async def get_body(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> BodySnapshot:
        """
        Parameters
        ----------
        id : str
            The celestial body id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BodySnapshot
            One body.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.world.get_body(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_body(id, request_options=request_options)
        return _response.data
