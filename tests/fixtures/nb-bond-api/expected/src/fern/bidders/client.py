

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.address import Address
from ..types.auction_id import AuctionId
from ..types.bidder import Bidder
from ..types.big_int_string import BigIntString
from ..types.bps import Bps
from ..types.sealed_bid import SealedBid
from .raw_client import AsyncRawBiddersClient, RawBiddersClient


OMIT = typing.cast(typing.Any, ...)


class BiddersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBiddersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBiddersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBiddersClient
        """
        return self._raw_client

    def list_bidders(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Bidder]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Bidder]
            All bidders in the roster

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.bidders.list_bidders()
        """
        _response = self._raw_client.list_bidders(request_options=request_options)
        return _response.data

    def create_bidder(
        self,
        *,
        name: str,
        private_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Bidder:
        """
        Parameters
        ----------
        name : str
            Human-readable bidder label

        private_key : typing.Optional[str]
            Optional import of an existing 32-byte hex key. Generated if omitted.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Bidder
            Newly created bidder

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.bidders.create_bidder(
            name="name",
        )
        """
        _response = self._raw_client.create_bidder(name=name, private_key=private_key, request_options=request_options)
        return _response.data

    def delete_bidder(self, address: Address, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        address : Address

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.bidders.delete_bidder(
            address="0x1234567890abcdef1234567890abcdef12345678",
        )
        """
        _response = self._raw_client.delete_bidder(address, request_options=request_options)
        return _response.data

    def submit_bidder_bid(
        self,
        address: Address,
        *,
        auction_id: AuctionId,
        units: BigIntString,
        rate: Bps,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SealedBid:
        """
        Parameters
        ----------
        address : Address

        auction_id : AuctionId

        units : BigIntString
            Bid size in 1000-NOK units

        rate : Bps
            Bid rate (bps). Interpretation depends on auction type — yield for RATE, price-per-100 for PRICE/BUYBACK.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SealedBid
            Sealed bid as accepted on-chain

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.bidders.submit_bidder_bid(
            address="0x1234567890abcdef1234567890abcdef12345678",
            auction_id="0x1234abcd00000000000000000000000000000000000000000000000000000000",
            units="1000000000000000000",
            rate="425",
        )
        """
        _response = self._raw_client.submit_bidder_bid(
            address, auction_id=auction_id, units=units, rate=rate, request_options=request_options
        )
        return _response.data


class AsyncBiddersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBiddersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBiddersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBiddersClient
        """
        return self._raw_client

    async def list_bidders(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Bidder]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Bidder]
            All bidders in the roster

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.bidders.list_bidders()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_bidders(request_options=request_options)
        return _response.data

    async def create_bidder(
        self,
        *,
        name: str,
        private_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Bidder:
        """
        Parameters
        ----------
        name : str
            Human-readable bidder label

        private_key : typing.Optional[str]
            Optional import of an existing 32-byte hex key. Generated if omitted.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Bidder
            Newly created bidder

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.bidders.create_bidder(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_bidder(
            name=name, private_key=private_key, request_options=request_options
        )
        return _response.data

    async def delete_bidder(self, address: Address, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        address : Address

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.bidders.delete_bidder(
                address="0x1234567890abcdef1234567890abcdef12345678",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_bidder(address, request_options=request_options)
        return _response.data

    async def submit_bidder_bid(
        self,
        address: Address,
        *,
        auction_id: AuctionId,
        units: BigIntString,
        rate: Bps,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SealedBid:
        """
        Parameters
        ----------
        address : Address

        auction_id : AuctionId

        units : BigIntString
            Bid size in 1000-NOK units

        rate : Bps
            Bid rate (bps). Interpretation depends on auction type — yield for RATE, price-per-100 for PRICE/BUYBACK.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SealedBid
            Sealed bid as accepted on-chain

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.bidders.submit_bidder_bid(
                address="0x1234567890abcdef1234567890abcdef12345678",
                auction_id="0x1234abcd00000000000000000000000000000000000000000000000000000000",
                units="1000000000000000000",
                rate="425",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_bidder_bid(
            address, auction_id=auction_id, units=units, rate=rate, request_options=request_options
        )
        return _response.data
