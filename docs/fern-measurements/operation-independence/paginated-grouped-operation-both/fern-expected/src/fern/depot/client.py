

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawDepotClient, RawDepotClient
from .types.read_depot_response import ReadDepotResponse


class DepotClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDepotClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDepotClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDepotClient
        """
        return self._raw_client

    def read(self, *, request_options: typing.Optional[RequestOptions] = None) -> ReadDepotResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReadDepotResponse
            Depot.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.depot.read()
        """
        _response = self._raw_client.read(request_options=request_options)
        return _response.data


class AsyncDepotClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDepotClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDepotClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDepotClient
        """
        return self._raw_client

    async def read(self, *, request_options: typing.Optional[RequestOptions] = None) -> ReadDepotResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReadDepotResponse
            Depot.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.depot.read()


        asyncio.run(main())
        """
        _response = await self._raw_client.read(request_options=request_options)
        return _response.data
