

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.address import Address
from ..types.big_int_string import BigIntString
from ..types.bond import Bond
from ..types.history_event import HistoryEvent
from ..types.isin import Isin
from .raw_client import AsyncRawBondsClient, RawBondsClient


OMIT = typing.cast(typing.Any, ...)


class BondsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBondsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBondsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBondsClient
        """
        return self._raw_client

    def list_bonds(
        self,
        *,
        test_mode: typing.Optional[bool] = None,
        include_disabled: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Bond]:
        """
        Parameters
        ----------
        test_mode : typing.Optional[bool]
            Sandbox-only umbrella "test mode" flag. The operator UI flips this from the top bar. Honoured only in `none` auth mode or for operator callers; ignored otherwise (the caller gets the sealed view and the normal close pre-check, not an error). When honoured, `testMode=true` enables: (a) unsealing of bids on auctions still in the BIDDING phase on bond / auction GETs; (b) skipping the API-side end-time pre-check on PATCH /v1/auctions/{id} (close) so the operator can attempt close before the bidding window expires — the on-chain contract still enforces `block.timestamp > metadata.end` and reverts with `InBidPhase()` if the window is open. Future test affordances will plumb through this same flag.

        include_disabled : typing.Optional[bool]
            When true, include soft-deleted bonds in the response. Disabled bonds are hidden by default to keep the operator working list focused. See DELETE /v1/bonds/{isin}.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Bond]
            All bonds. Primary cache-priming call for the UI.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.bonds.list_bonds()
        """
        _response = self._raw_client.list_bonds(
            test_mode=test_mode, include_disabled=include_disabled, request_options=request_options
        )
        return _response.data

    def create_bond(
        self, *, isin: Isin, maturity_duration: BigIntString, request_options: typing.Optional[RequestOptions] = None
    ) -> Bond:
        """
        Operator-only issuer action. In `entra` auth mode the bearer token must carry an operator App Role; any other recognised role gets 403 Forbidden before the request is validated. Open in `none` mode.

        Parameters
        ----------
        isin : Isin

        maturity_duration : BigIntString
            Maturity in DURATION_SCALAR units. The contract multiplies by DURATION_SCALAR; do not pre-convert.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Bond
            Newly created bond with no auctions yet

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.bonds.create_bond(
            isin="NO0012345678",
            maturity_duration="1000000000000000000",
        )
        """
        _response = self._raw_client.create_bond(
            isin=isin, maturity_duration=maturity_duration, request_options=request_options
        )
        return _response.data

    def get_bond(
        self,
        isin: Isin,
        *,
        test_mode: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Bond:
        """
        Parameters
        ----------
        isin : Isin

        test_mode : typing.Optional[bool]
            Sandbox-only umbrella "test mode" flag. The operator UI flips this from the top bar. Honoured only in `none` auth mode or for operator callers; ignored otherwise (the caller gets the sealed view and the normal close pre-check, not an error). When honoured, `testMode=true` enables: (a) unsealing of bids on auctions still in the BIDDING phase on bond / auction GETs; (b) skipping the API-side end-time pre-check on PATCH /v1/auctions/{id} (close) so the operator can attempt close before the bidding window expires — the on-chain contract still enforces `block.timestamp > metadata.end` and reverts with `InBidPhase()` if the window is open. Future test affordances will plumb through this same flag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Bond
            Bond resource

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.bonds.get_bond(
            isin="NO0012345678",
        )
        """
        _response = self._raw_client.get_bond(isin, test_mode=test_mode, request_options=request_options)
        return _response.data

    def disable_bond(self, isin: Isin, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Operator-only issuer action. In `entra` auth mode the bearer token must carry an operator App Role; any other recognised role gets 403 Forbidden before the request is validated. Open in `none` mode.

        Parameters
        ----------
        isin : Isin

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
        client.bonds.disable_bond(
            isin="NO0012345678",
        )
        """
        _response = self._raw_client.disable_bond(isin, request_options=request_options)
        return _response.data

    def pay_coupon(
        self,
        isin: Isin,
        *,
        holders: typing.Optional[typing.Sequence[Address]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Bond:
        """
        Parameters
        ----------
        isin : Isin

        holders : typing.Optional[typing.Sequence[Address]]
            Explicit holder set, or null to let the API resolve every current holder. Must cover the whole partition supply; duplicates are rejected.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Bond
            Updated bond after submitting the coupon-payment tx

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.bonds.pay_coupon(
            isin="NO0012345678",
            holders=["0x1234567890abcdef1234567890abcdef12345678"],
        )
        """
        _response = self._raw_client.pay_coupon(isin, holders=holders, request_options=request_options)
        return _response.data

    def list_bond_history(
        self,
        isin: Isin,
        *,
        before: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[HistoryEvent]:
        """
        Parameters
        ----------
        isin : Isin

        before : typing.Optional[int]
            Return events with block < this value

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[HistoryEvent]
            Event history

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.bonds.list_bond_history(
            isin="NO0012345678",
        )
        """
        _response = self._raw_client.list_bond_history(
            isin, before=before, limit=limit, request_options=request_options
        )
        return _response.data


class AsyncBondsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBondsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBondsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBondsClient
        """
        return self._raw_client

    async def list_bonds(
        self,
        *,
        test_mode: typing.Optional[bool] = None,
        include_disabled: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Bond]:
        """
        Parameters
        ----------
        test_mode : typing.Optional[bool]
            Sandbox-only umbrella "test mode" flag. The operator UI flips this from the top bar. Honoured only in `none` auth mode or for operator callers; ignored otherwise (the caller gets the sealed view and the normal close pre-check, not an error). When honoured, `testMode=true` enables: (a) unsealing of bids on auctions still in the BIDDING phase on bond / auction GETs; (b) skipping the API-side end-time pre-check on PATCH /v1/auctions/{id} (close) so the operator can attempt close before the bidding window expires — the on-chain contract still enforces `block.timestamp > metadata.end` and reverts with `InBidPhase()` if the window is open. Future test affordances will plumb through this same flag.

        include_disabled : typing.Optional[bool]
            When true, include soft-deleted bonds in the response. Disabled bonds are hidden by default to keep the operator working list focused. See DELETE /v1/bonds/{isin}.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Bond]
            All bonds. Primary cache-priming call for the UI.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.bonds.list_bonds()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_bonds(
            test_mode=test_mode, include_disabled=include_disabled, request_options=request_options
        )
        return _response.data

    async def create_bond(
        self, *, isin: Isin, maturity_duration: BigIntString, request_options: typing.Optional[RequestOptions] = None
    ) -> Bond:
        """
        Operator-only issuer action. In `entra` auth mode the bearer token must carry an operator App Role; any other recognised role gets 403 Forbidden before the request is validated. Open in `none` mode.

        Parameters
        ----------
        isin : Isin

        maturity_duration : BigIntString
            Maturity in DURATION_SCALAR units. The contract multiplies by DURATION_SCALAR; do not pre-convert.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Bond
            Newly created bond with no auctions yet

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.bonds.create_bond(
                isin="NO0012345678",
                maturity_duration="1000000000000000000",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_bond(
            isin=isin, maturity_duration=maturity_duration, request_options=request_options
        )
        return _response.data

    async def get_bond(
        self,
        isin: Isin,
        *,
        test_mode: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Bond:
        """
        Parameters
        ----------
        isin : Isin

        test_mode : typing.Optional[bool]
            Sandbox-only umbrella "test mode" flag. The operator UI flips this from the top bar. Honoured only in `none` auth mode or for operator callers; ignored otherwise (the caller gets the sealed view and the normal close pre-check, not an error). When honoured, `testMode=true` enables: (a) unsealing of bids on auctions still in the BIDDING phase on bond / auction GETs; (b) skipping the API-side end-time pre-check on PATCH /v1/auctions/{id} (close) so the operator can attempt close before the bidding window expires — the on-chain contract still enforces `block.timestamp > metadata.end` and reverts with `InBidPhase()` if the window is open. Future test affordances will plumb through this same flag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Bond
            Bond resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.bonds.get_bond(
                isin="NO0012345678",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_bond(isin, test_mode=test_mode, request_options=request_options)
        return _response.data

    async def disable_bond(self, isin: Isin, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Operator-only issuer action. In `entra` auth mode the bearer token must carry an operator App Role; any other recognised role gets 403 Forbidden before the request is validated. Open in `none` mode.

        Parameters
        ----------
        isin : Isin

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
            await client.bonds.disable_bond(
                isin="NO0012345678",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.disable_bond(isin, request_options=request_options)
        return _response.data

    async def pay_coupon(
        self,
        isin: Isin,
        *,
        holders: typing.Optional[typing.Sequence[Address]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Bond:
        """
        Parameters
        ----------
        isin : Isin

        holders : typing.Optional[typing.Sequence[Address]]
            Explicit holder set, or null to let the API resolve every current holder. Must cover the whole partition supply; duplicates are rejected.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Bond
            Updated bond after submitting the coupon-payment tx

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.bonds.pay_coupon(
                isin="NO0012345678",
                holders=["0x1234567890abcdef1234567890abcdef12345678"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.pay_coupon(isin, holders=holders, request_options=request_options)
        return _response.data

    async def list_bond_history(
        self,
        isin: Isin,
        *,
        before: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[HistoryEvent]:
        """
        Parameters
        ----------
        isin : Isin

        before : typing.Optional[int]
            Return events with block < this value

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[HistoryEvent]
            Event history

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.bonds.list_bond_history(
                isin="NO0012345678",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_bond_history(
            isin, before=before, limit=limit, request_options=request_options
        )
        return _response.data
