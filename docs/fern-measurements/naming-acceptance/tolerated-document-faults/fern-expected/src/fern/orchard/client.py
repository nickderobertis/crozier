

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.orchard import Orchard
from .raw_client import AsyncRawOrchardClient, RawOrchardClient


OMIT = typing.cast(typing.Any, ...)


class OrchardClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOrchardClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOrchardClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOrchardClient
        """
        return self._raw_client

    def list_orchards(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Orchard]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Orchard]
            The orchards.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.orchard.list_orchards()
        """
        _response = self._raw_client.list_orchards(request_options=request_options)
        return _response.data

    def add_orchard(self, *, name: str, request_options: typing.Optional[RequestOptions] = None) -> Orchard:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Orchard
            The orchard.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.orchard.add_orchard(
            name="name",
        )
        """
        _response = self._raw_client.add_orchard(name=name, request_options=request_options)
        return _response.data


class AsyncOrchardClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOrchardClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOrchardClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOrchardClient
        """
        return self._raw_client

    async def list_orchards(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Orchard]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Orchard]
            The orchards.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.orchard.list_orchards()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_orchards(request_options=request_options)
        return _response.data

    async def add_orchard(self, *, name: str, request_options: typing.Optional[RequestOptions] = None) -> Orchard:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Orchard
            The orchard.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.orchard.add_orchard(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_orchard(name=name, request_options=request_options)
        return _response.data
