

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.listing import Listing
from .raw_client import AsyncRawStylesClient, RawStylesClient
from .types.get_styles_request_f import GetStylesRequestF


class StylesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStylesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStylesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStylesClient
        """
        return self._raw_client

    def get_styles(
        self, *, f: typing.Optional[GetStylesRequestF] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> Listing:
        """
        Parameters
        ----------
        f : typing.Optional[GetStylesRequestF]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Listing
            The styles.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.styles.get_styles()
        """
        _response = self._raw_client.get_styles(f=f, request_options=request_options)
        return _response.data


class AsyncStylesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStylesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStylesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStylesClient
        """
        return self._raw_client

    async def get_styles(
        self, *, f: typing.Optional[GetStylesRequestF] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> Listing:
        """
        Parameters
        ----------
        f : typing.Optional[GetStylesRequestF]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Listing
            The styles.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.styles.get_styles()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_styles(f=f, request_options=request_options)
        return _response.data
