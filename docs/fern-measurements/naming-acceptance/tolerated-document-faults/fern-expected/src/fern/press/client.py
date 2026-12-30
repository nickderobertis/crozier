

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.tool import Tool
from ..types.yield_ import Yield
from .raw_client import AsyncRawPressClient, RawPressClient


class PressClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPressClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPressClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPressClient
        """
        return self._raw_client

    def get_yield(self, *, request_options: typing.Optional[RequestOptions] = None) -> Yield:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Yield
            The yield.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.press.get_yield()
        """
        _response = self._raw_client.get_yield(request_options=request_options)
        return _response.data

    def list_tools(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Tool]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Tool]
            The tools.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.press.list_tools()
        """
        _response = self._raw_client.list_tools(request_options=request_options)
        return _response.data


class AsyncPressClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPressClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPressClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPressClient
        """
        return self._raw_client

    async def get_yield(self, *, request_options: typing.Optional[RequestOptions] = None) -> Yield:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Yield
            The yield.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.press.get_yield()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_yield(request_options=request_options)
        return _response.data

    async def list_tools(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Tool]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Tool]
            The tools.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.press.list_tools()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_tools(request_options=request_options)
        return _response.data
