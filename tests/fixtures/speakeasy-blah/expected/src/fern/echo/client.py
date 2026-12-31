

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.echo_response import EchoResponse
from .raw_client import AsyncRawEchoClient, RawEchoClient


class EchoClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEchoClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEchoClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEchoClient
        """
        return self._raw_client

    def query_echo(self, *, request_options: typing.Optional[RequestOptions] = None) -> EchoResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EchoResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.echo.query_echo()
        """
        _response = self._raw_client.query_echo(request_options=request_options)
        return _response.data

    def jsonecho(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Echo's back the request

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.echo.jsonecho()
        """
        _response = self._raw_client.jsonecho(request_options=request_options)
        return _response.data


class AsyncEchoClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEchoClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEchoClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEchoClient
        """
        return self._raw_client

    async def query_echo(self, *, request_options: typing.Optional[RequestOptions] = None) -> EchoResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EchoResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.echo.query_echo()


        asyncio.run(main())
        """
        _response = await self._raw_client.query_echo(request_options=request_options)
        return _response.data

    async def jsonecho(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Echo's back the request

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.echo.jsonecho()


        asyncio.run(main())
        """
        _response = await self._raw_client.jsonecho(request_options=request_options)
        return _response.data
