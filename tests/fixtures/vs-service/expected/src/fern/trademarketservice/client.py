

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.trademarket_v1create_response import TrademarketV1CreateResponse
from .raw_client import AsyncRawTrademarketserviceClient, RawTrademarketserviceClient


OMIT = typing.cast(typing.Any, ...)


class TrademarketserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTrademarketserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTrademarketserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTrademarketserviceClient
        """
        return self._raw_client

    def create(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> TrademarketV1CreateResponse:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrademarketV1CreateResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.trademarketservice.create(
            name="name",
        )
        """
        _response = self._raw_client.create(name=name, request_options=request_options)
        return _response.data


class AsyncTrademarketserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTrademarketserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTrademarketserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTrademarketserviceClient
        """
        return self._raw_client

    async def create(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> TrademarketV1CreateResponse:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrademarketV1CreateResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.trademarketservice.create(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create(name=name, request_options=request_options)
        return _response.data
