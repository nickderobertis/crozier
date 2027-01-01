

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.auction import Auction
from ..types.auction_id import AuctionId
from ..types.auction_type import AuctionType
from ..types.bid_index import BidIndex
from ..types.big_int_string import BigIntString
from ..types.bond import Bond
from ..types.bps import Bps
from ..types.isin import Isin
from .raw_client import AsyncRawAuctionsClient, RawAuctionsClient
from .types.close_auction_body_status import CloseAuctionBodyStatus


OMIT = typing.cast(typing.Any, ...)


class AuctionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuctionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuctionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuctionsClient
        """
        return self._raw_client

    def create_auction(
        self,
        isin: Isin,
        *,
        type: AuctionType,
        end: BigIntString,
        size: BigIntString,
        maturity_duration: typing.Optional[BigIntString] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Bond:
        """
        Operator-only issuer action. In `entra` auth mode the bearer token must carry an operator App Role; any other recognised role gets 403 Forbidden before the request is validated. Open in `none` mode.

        Parameters
        ----------
        isin : Isin

        type : AuctionType

        end : BigIntString
            Auction close timestamp (unix seconds)

        size : BigIntString
            Offering or buyback size in 1000-NOK units

        maturity_duration : typing.Optional[BigIntString]
            Maturity in DURATION_SCALAR units (years on a real chain; sandbox treats each unit as 60 seconds for fast testing). The contract multiplies by DURATION_SCALAR to derive seconds — do not pre-convert. Required for RATE auctions; null otherwise.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Bond
            Updated bond with the new auction appended

        Examples
        --------
        from fern import AuctionType, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.auctions.create_auction(
            isin="NO0012345678",
            type=AuctionType.RATE,
            end="1000000000000000000",
            size="1000000000000000000",
            maturity_duration="1000000000000000000",
        )
        """
        _response = self._raw_client.create_auction(
            isin, type=type, end=end, size=size, maturity_duration=maturity_duration, request_options=request_options
        )
        return _response.data

    def list_auctions(
        self, *, test_mode: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Auction]:
        """
        Parameters
        ----------
        test_mode : typing.Optional[bool]
            Sandbox-only umbrella "test mode" flag. The operator UI flips this from the top bar. Honoured only in `none` auth mode or for operator callers; ignored otherwise (the caller gets the sealed view and the normal close pre-check, not an error). When honoured, `testMode=true` enables: (a) unsealing of bids on auctions still in the BIDDING phase on bond / auction GETs; (b) skipping the API-side end-time pre-check on PATCH /v1/auctions/{id} (close) so the operator can attempt close before the bidding window expires — the on-chain contract still enforces `block.timestamp > metadata.end` and reverts with `InBidPhase()` if the window is open. Future test affordances will plumb through this same flag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Auction]
            All auctions with bids and allocations

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.auctions.list_auctions()
        """
        _response = self._raw_client.list_auctions(test_mode=test_mode, request_options=request_options)
        return _response.data

    def get_auction(
        self,
        auction_id: AuctionId,
        *,
        test_mode: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Auction:
        """
        Parameters
        ----------
        auction_id : AuctionId

        test_mode : typing.Optional[bool]
            Sandbox-only umbrella "test mode" flag. The operator UI flips this from the top bar. Honoured only in `none` auth mode or for operator callers; ignored otherwise (the caller gets the sealed view and the normal close pre-check, not an error). When honoured, `testMode=true` enables: (a) unsealing of bids on auctions still in the BIDDING phase on bond / auction GETs; (b) skipping the API-side end-time pre-check on PATCH /v1/auctions/{id} (close) so the operator can attempt close before the bidding window expires — the on-chain contract still enforces `block.timestamp > metadata.end` and reverts with `InBidPhase()` if the window is open. Future test affordances will plumb through this same flag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Auction
            Auction resource

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.auctions.get_auction(
            auction_id="0x1234abcd00000000000000000000000000000000000000000000000000000000",
        )
        """
        _response = self._raw_client.get_auction(auction_id, test_mode=test_mode, request_options=request_options)
        return _response.data

    def cancel_auction(
        self, auction_id: AuctionId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Auction:
        """
        Operator-only issuer action. In `entra` auth mode the bearer token must carry an operator App Role; any other recognised role gets 403 Forbidden before the request is validated. Open in `none` mode.

        Parameters
        ----------
        auction_id : AuctionId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Auction
            Cancelled auction (status="cancelled")

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.auctions.cancel_auction(
            auction_id="0x1234abcd00000000000000000000000000000000000000000000000000000000",
        )
        """
        _response = self._raw_client.cancel_auction(auction_id, request_options=request_options)
        return _response.data

    def close_auction(
        self,
        auction_id: AuctionId,
        *,
        status: CloseAuctionBodyStatus,
        test_mode: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Auction:
        """
        Operator-only issuer action. In `entra` auth mode the bearer token must carry an operator App Role; any other recognised role gets 403 Forbidden before the request is validated. Open in `none` mode.

        Parameters
        ----------
        auction_id : AuctionId

        status : CloseAuctionBodyStatus
            Target status. Only "closed" is accepted today; enum extensible later.

        test_mode : typing.Optional[bool]
            Sandbox-only umbrella "test mode" flag. The operator UI flips this from the top bar. Honoured only in `none` auth mode or for operator callers; ignored otherwise (the caller gets the sealed view and the normal close pre-check, not an error). When honoured, `testMode=true` enables: (a) unsealing of bids on auctions still in the BIDDING phase on bond / auction GETs; (b) skipping the API-side end-time pre-check on PATCH /v1/auctions/{id} (close) so the operator can attempt close before the bidding window expires — the on-chain contract still enforces `block.timestamp > metadata.end` and reverts with `InBidPhase()` if the window is open. Future test affordances will plumb through this same flag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Auction
            Updated auction after the state transition

        Examples
        --------
        from fern.auctions import CloseAuctionBodyStatus

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.auctions.close_auction(
            auction_id="0x1234abcd00000000000000000000000000000000000000000000000000000000",
            status=CloseAuctionBodyStatus.CLOSED,
        )
        """
        _response = self._raw_client.close_auction(
            auction_id, status=status, test_mode=test_mode, request_options=request_options
        )
        return _response.data

    def finalise_auction(
        self,
        auction_id: AuctionId,
        *,
        approve: bool,
        winning_bid_indexes: typing.Sequence[BidIndex],
        expected_clearing_rate: Bps,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Auction:
        """
        Operator-only issuer action. In `entra` auth mode the bearer token must carry an operator App Role; any other recognised role gets 403 Forbidden before the request is validated. Open in `none` mode.

        Parameters
        ----------
        auction_id : AuctionId

        approve : bool
            Approve and submit the selected allocation on-chain.

        winning_bid_indexes : typing.Sequence[BidIndex]
            Sealed-bid indexes (each Bid.bidIndex) selected as winners. The server recomputes the allocation over exactly these bids and ignores all unselected bids.

        expected_clearing_rate : Bps

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Auction
            Updated auction after finalisation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.auctions.finalise_auction(
            auction_id="0x1234abcd00000000000000000000000000000000000000000000000000000000",
            approve=True,
            winning_bid_indexes=[1],
            expected_clearing_rate="425",
        )
        """
        _response = self._raw_client.finalise_auction(
            auction_id,
            approve=approve,
            winning_bid_indexes=winning_bid_indexes,
            expected_clearing_rate=expected_clearing_rate,
            request_options=request_options,
        )
        return _response.data


class AsyncAuctionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuctionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuctionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuctionsClient
        """
        return self._raw_client

    async def create_auction(
        self,
        isin: Isin,
        *,
        type: AuctionType,
        end: BigIntString,
        size: BigIntString,
        maturity_duration: typing.Optional[BigIntString] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Bond:
        """
        Operator-only issuer action. In `entra` auth mode the bearer token must carry an operator App Role; any other recognised role gets 403 Forbidden before the request is validated. Open in `none` mode.

        Parameters
        ----------
        isin : Isin

        type : AuctionType

        end : BigIntString
            Auction close timestamp (unix seconds)

        size : BigIntString
            Offering or buyback size in 1000-NOK units

        maturity_duration : typing.Optional[BigIntString]
            Maturity in DURATION_SCALAR units (years on a real chain; sandbox treats each unit as 60 seconds for fast testing). The contract multiplies by DURATION_SCALAR to derive seconds — do not pre-convert. Required for RATE auctions; null otherwise.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Bond
            Updated bond with the new auction appended

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AuctionType

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.auctions.create_auction(
                isin="NO0012345678",
                type=AuctionType.RATE,
                end="1000000000000000000",
                size="1000000000000000000",
                maturity_duration="1000000000000000000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_auction(
            isin, type=type, end=end, size=size, maturity_duration=maturity_duration, request_options=request_options
        )
        return _response.data

    async def list_auctions(
        self, *, test_mode: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Auction]:
        """
        Parameters
        ----------
        test_mode : typing.Optional[bool]
            Sandbox-only umbrella "test mode" flag. The operator UI flips this from the top bar. Honoured only in `none` auth mode or for operator callers; ignored otherwise (the caller gets the sealed view and the normal close pre-check, not an error). When honoured, `testMode=true` enables: (a) unsealing of bids on auctions still in the BIDDING phase on bond / auction GETs; (b) skipping the API-side end-time pre-check on PATCH /v1/auctions/{id} (close) so the operator can attempt close before the bidding window expires — the on-chain contract still enforces `block.timestamp > metadata.end` and reverts with `InBidPhase()` if the window is open. Future test affordances will plumb through this same flag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Auction]
            All auctions with bids and allocations

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.auctions.list_auctions()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_auctions(test_mode=test_mode, request_options=request_options)
        return _response.data

    async def get_auction(
        self,
        auction_id: AuctionId,
        *,
        test_mode: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Auction:
        """
        Parameters
        ----------
        auction_id : AuctionId

        test_mode : typing.Optional[bool]
            Sandbox-only umbrella "test mode" flag. The operator UI flips this from the top bar. Honoured only in `none` auth mode or for operator callers; ignored otherwise (the caller gets the sealed view and the normal close pre-check, not an error). When honoured, `testMode=true` enables: (a) unsealing of bids on auctions still in the BIDDING phase on bond / auction GETs; (b) skipping the API-side end-time pre-check on PATCH /v1/auctions/{id} (close) so the operator can attempt close before the bidding window expires — the on-chain contract still enforces `block.timestamp > metadata.end` and reverts with `InBidPhase()` if the window is open. Future test affordances will plumb through this same flag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Auction
            Auction resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.auctions.get_auction(
                auction_id="0x1234abcd00000000000000000000000000000000000000000000000000000000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_auction(auction_id, test_mode=test_mode, request_options=request_options)
        return _response.data

    async def cancel_auction(
        self, auction_id: AuctionId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Auction:
        """
        Operator-only issuer action. In `entra` auth mode the bearer token must carry an operator App Role; any other recognised role gets 403 Forbidden before the request is validated. Open in `none` mode.

        Parameters
        ----------
        auction_id : AuctionId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Auction
            Cancelled auction (status="cancelled")

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.auctions.cancel_auction(
                auction_id="0x1234abcd00000000000000000000000000000000000000000000000000000000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_auction(auction_id, request_options=request_options)
        return _response.data

    async def close_auction(
        self,
        auction_id: AuctionId,
        *,
        status: CloseAuctionBodyStatus,
        test_mode: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Auction:
        """
        Operator-only issuer action. In `entra` auth mode the bearer token must carry an operator App Role; any other recognised role gets 403 Forbidden before the request is validated. Open in `none` mode.

        Parameters
        ----------
        auction_id : AuctionId

        status : CloseAuctionBodyStatus
            Target status. Only "closed" is accepted today; enum extensible later.

        test_mode : typing.Optional[bool]
            Sandbox-only umbrella "test mode" flag. The operator UI flips this from the top bar. Honoured only in `none` auth mode or for operator callers; ignored otherwise (the caller gets the sealed view and the normal close pre-check, not an error). When honoured, `testMode=true` enables: (a) unsealing of bids on auctions still in the BIDDING phase on bond / auction GETs; (b) skipping the API-side end-time pre-check on PATCH /v1/auctions/{id} (close) so the operator can attempt close before the bidding window expires — the on-chain contract still enforces `block.timestamp > metadata.end` and reverts with `InBidPhase()` if the window is open. Future test affordances will plumb through this same flag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Auction
            Updated auction after the state transition

        Examples
        --------
        import asyncio

        from fern.auctions import CloseAuctionBodyStatus

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.auctions.close_auction(
                auction_id="0x1234abcd00000000000000000000000000000000000000000000000000000000",
                status=CloseAuctionBodyStatus.CLOSED,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.close_auction(
            auction_id, status=status, test_mode=test_mode, request_options=request_options
        )
        return _response.data

    async def finalise_auction(
        self,
        auction_id: AuctionId,
        *,
        approve: bool,
        winning_bid_indexes: typing.Sequence[BidIndex],
        expected_clearing_rate: Bps,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Auction:
        """
        Operator-only issuer action. In `entra` auth mode the bearer token must carry an operator App Role; any other recognised role gets 403 Forbidden before the request is validated. Open in `none` mode.

        Parameters
        ----------
        auction_id : AuctionId

        approve : bool
            Approve and submit the selected allocation on-chain.

        winning_bid_indexes : typing.Sequence[BidIndex]
            Sealed-bid indexes (each Bid.bidIndex) selected as winners. The server recomputes the allocation over exactly these bids and ignores all unselected bids.

        expected_clearing_rate : Bps

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Auction
            Updated auction after finalisation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.auctions.finalise_auction(
                auction_id="0x1234abcd00000000000000000000000000000000000000000000000000000000",
                approve=True,
                winning_bid_indexes=[1],
                expected_clearing_rate="425",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.finalise_auction(
            auction_id,
            approve=approve,
            winning_bid_indexes=winning_bid_indexes,
            expected_clearing_rate=expected_clearing_rate,
            request_options=request_options,
        )
        return _response.data
