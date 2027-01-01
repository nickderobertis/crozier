

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawSettlementRuntimeClient, RawSettlementRuntimeClient
from .types.get_runtime_deal_payment_intent_response import GetRuntimeDealPaymentIntentResponse
from .types.get_runtime_wallet_balance_response import GetRuntimeWalletBalanceResponse
from .types.runtime_accept_deal_response import RuntimeAcceptDealResponse
from .types.runtime_mock_pay_deal_response import RuntimeMockPayDealResponse


OMIT = typing.cast(typing.Any, ...)


class SettlementRuntimeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSettlementRuntimeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSettlementRuntimeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSettlementRuntimeClient
        """
        return self._raw_client

    def get_runtime_wallet_balance(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetRuntimeWalletBalanceResponse:
        """
        Returns the current Lightning wallet balance and payment-backend status. `balance_known` will be `false` if the backend cannot report a balance (e.g. in mock mode or when the LND connection is down).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetRuntimeWalletBalanceResponse
            Wallet balance snapshot.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.settlement_runtime.get_runtime_wallet_balance()
        """
        _response = self._raw_client.get_runtime_wallet_balance(request_options=request_options)
        return _response.data

    def get_runtime_deal_payment_intent(
        self, deal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetRuntimeDealPaymentIntentResponse:
        """
        Returns the current `LightningWalletIntent` for an outbound deal. Call this to obtain invoice details, check payment state, and determine whether the preimage can be released. Poll this endpoint as invoices are paid to observe state transitions.

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetRuntimeDealPaymentIntentResponse
            Payment intent.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.settlement_runtime.get_runtime_deal_payment_intent(
            deal_id="deal_id",
        )
        """
        _response = self._raw_client.get_runtime_deal_payment_intent(deal_id, request_options=request_options)
        return _response.data

    def runtime_mock_pay_deal(
        self,
        deal_id: str,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RuntimeMockPayDealResponse:
        """
        Simulates Lightning payment for an outbound deal on the runtime side. Only functional in `mock_hold_invoice` mode. Triggers the provider's mock-pay endpoint and returns the updated deal and payment intent.

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RuntimeMockPayDealResponse
            Updated deal record and payment intent.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.settlement_runtime.runtime_mock_pay_deal(
            deal_id="deal_id",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.runtime_mock_pay_deal(deal_id, request=request, request_options=request_options)
        return _response.data

    def runtime_accept_deal(
        self,
        deal_id: str,
        *,
        expected_result_hash: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RuntimeAcceptDealResponse:
        """
        Releases the success preimage to the provider, finalizing the Lightning success-fee settlement. Call this after verifying the deal result to your satisfaction. Optionally supply `expected_result_hash` as an additional safety check.

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        expected_result_hash : typing.Optional[str]
            Optional SHA-256 hash of the expected result. If supplied, the runtime verifies the actual result hash matches before releasing the preimage.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RuntimeAcceptDealResponse
            Deal accepted; preimage released.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.settlement_runtime.runtime_accept_deal(
            deal_id="deal_id",
        )
        """
        _response = self._raw_client.runtime_accept_deal(
            deal_id, expected_result_hash=expected_result_hash, request_options=request_options
        )
        return _response.data


class AsyncSettlementRuntimeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSettlementRuntimeClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSettlementRuntimeClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSettlementRuntimeClient
        """
        return self._raw_client

    async def get_runtime_wallet_balance(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetRuntimeWalletBalanceResponse:
        """
        Returns the current Lightning wallet balance and payment-backend status. `balance_known` will be `false` if the backend cannot report a balance (e.g. in mock mode or when the LND connection is down).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetRuntimeWalletBalanceResponse
            Wallet balance snapshot.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settlement_runtime.get_runtime_wallet_balance()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_runtime_wallet_balance(request_options=request_options)
        return _response.data

    async def get_runtime_deal_payment_intent(
        self, deal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetRuntimeDealPaymentIntentResponse:
        """
        Returns the current `LightningWalletIntent` for an outbound deal. Call this to obtain invoice details, check payment state, and determine whether the preimage can be released. Poll this endpoint as invoices are paid to observe state transitions.

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetRuntimeDealPaymentIntentResponse
            Payment intent.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settlement_runtime.get_runtime_deal_payment_intent(
                deal_id="deal_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_runtime_deal_payment_intent(deal_id, request_options=request_options)
        return _response.data

    async def runtime_mock_pay_deal(
        self,
        deal_id: str,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RuntimeMockPayDealResponse:
        """
        Simulates Lightning payment for an outbound deal on the runtime side. Only functional in `mock_hold_invoice` mode. Triggers the provider's mock-pay endpoint and returns the updated deal and payment intent.

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RuntimeMockPayDealResponse
            Updated deal record and payment intent.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settlement_runtime.runtime_mock_pay_deal(
                deal_id="deal_id",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_mock_pay_deal(
            deal_id, request=request, request_options=request_options
        )
        return _response.data

    async def runtime_accept_deal(
        self,
        deal_id: str,
        *,
        expected_result_hash: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RuntimeAcceptDealResponse:
        """
        Releases the success preimage to the provider, finalizing the Lightning success-fee settlement. Call this after verifying the deal result to your satisfaction. Optionally supply `expected_result_hash` as an additional safety check.

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        expected_result_hash : typing.Optional[str]
            Optional SHA-256 hash of the expected result. If supplied, the runtime verifies the actual result hash matches before releasing the preimage.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RuntimeAcceptDealResponse
            Deal accepted; preimage released.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settlement_runtime.runtime_accept_deal(
                deal_id="deal_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.runtime_accept_deal(
            deal_id, expected_result_hash=expected_result_hash, request_options=request_options
        )
        return _response.data
