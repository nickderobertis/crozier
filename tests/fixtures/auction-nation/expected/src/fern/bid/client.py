

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.bid_vm import BidVm
from .raw_client import AsyncRawBidClient, RawBidClient


class BidClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBidClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBidClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBidClient
        """
        return self._raw_client

    def getbidbyuserid(
        self, user_id: typing.Optional[str], *, request_options: typing.Optional[RequestOptions] = None
    ) -> BidVm:
        """
        Parameters
        ----------
        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BidVm


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bid.getbidbyuserid(
            user_id="userId",
        )
        """
        _response = self._raw_client.getbidbyuserid(user_id, request_options=request_options)
        return _response.data


class AsyncBidClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBidClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBidClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBidClient
        """
        return self._raw_client

    async def getbidbyuserid(
        self, user_id: typing.Optional[str], *, request_options: typing.Optional[RequestOptions] = None
    ) -> BidVm:
        """
        Parameters
        ----------
        user_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BidVm


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bid.getbidbyuserid(
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getbidbyuserid(user_id, request_options=request_options)
        return _response.data
