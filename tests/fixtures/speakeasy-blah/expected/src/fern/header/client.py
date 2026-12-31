

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.server_response import ServerResponse
from .raw_client import AsyncRawHeaderClient, RawHeaderClient


OMIT = typing.cast(typing.Any, ...)


class HeaderClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawHeaderClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawHeaderClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawHeaderClient
        """
        return self._raw_client

    def send_headers(
        self, *, custom_header: str, value: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Sends a single header params

        Parameters
        ----------
        custom_header : str


        value : str
            Represents the value of the custom header

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.header.send_headers(
            custom_header="custom-header",
            value="value",
        )
        """
        _response = self._raw_client.send_headers(
            custom_header=custom_header, value=value, request_options=request_options
        )
        return _response.data


class AsyncHeaderClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawHeaderClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawHeaderClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawHeaderClient
        """
        return self._raw_client

    async def send_headers(
        self, *, custom_header: str, value: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ServerResponse:
        """
        Sends a single header params

        Parameters
        ----------
        custom_header : str


        value : str
            Represents the value of the custom header

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ServerResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.header.send_headers(
                custom_header="custom-header",
                value="value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_headers(
            custom_header=custom_header, value=value, request_options=request_options
        )
        return _response.data
