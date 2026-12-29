

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawNodeClient, RawNodeClient


class NodeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawNodeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawNodeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawNodeClient
        """
        return self._raw_client

    def get_node(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        ID of the node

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
            token="YOUR_TOKEN",
        )
        client.node.get_node()
        """
        _response = self._raw_client.get_node(request_options=request_options)
        return _response.data


class AsyncNodeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawNodeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawNodeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawNodeClient
        """
        return self._raw_client

    async def get_node(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        ID of the node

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.node.get_node()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_node(request_options=request_options)
        return _response.data
