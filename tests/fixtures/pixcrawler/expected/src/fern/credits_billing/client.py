

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.credit_account_response import CreditAccountResponse
from ..types.credit_transaction_list_response import CreditTransactionListResponse
from ..types.credit_transaction_response import CreditTransactionResponse
from ..types.transaction_type import TransactionType
from .raw_client import AsyncRawCreditsBillingClient, RawCreditsBillingClient


class CreditsBillingClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCreditsBillingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCreditsBillingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCreditsBillingClient
        """
        return self._raw_client

    def get_credit_balance(self, *, request_options: typing.Optional[RequestOptions] = None) -> CreditAccountResponse:
        """
        Retrieve the current credit balance and account settings for the authenticated user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreditAccountResponse
            Successfully retrieved credit balance

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.credits_billing.get_credit_balance()
        """
        _response = self._raw_client.get_credit_balance(request_options=request_options)
        return _response.data

    def get_credit_transactions(
        self,
        *,
        skip: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        type: typing.Optional[TransactionType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreditTransactionListResponse:
        """
        Retrieve transaction history for the authenticated user with pagination and filtering.

        Parameters
        ----------
        skip : typing.Optional[int]
            Number of items to skip for pagination

        limit : typing.Optional[int]
            Maximum items to return (max: 100)

        type : typing.Optional[TransactionType]
            Filter by transaction type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreditTransactionListResponse
            Successfully retrieved transactions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.credits_billing.get_credit_transactions()
        """
        _response = self._raw_client.get_credit_transactions(
            skip=skip, limit=limit, type=type, request_options=request_options
        )
        return _response.data

    def purchase_credits(
        self,
        *,
        amount: int,
        payment_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreditTransactionResponse:
        """
        Purchase credits via payment integration (Lemon Squeezy). This endpoint creates a transaction record.

        Parameters
        ----------
        amount : int
            Amount of credits to purchase

        payment_id : typing.Optional[str]
            Lemon Squeezy order ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreditTransactionResponse
            Credit purchase successful

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.credits_billing.purchase_credits(
            amount=1,
        )
        """
        _response = self._raw_client.purchase_credits(
            amount=amount, payment_id=payment_id, request_options=request_options
        )
        return _response.data

    def get_credit_usage(
        self, *, days: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve usage statistics and metrics for the authenticated user over a specified period.

        Parameters
        ----------
        days : typing.Optional[int]
            Number of days to analyze (1-365)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successfully retrieved usage metrics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.credits_billing.get_credit_usage()
        """
        _response = self._raw_client.get_credit_usage(days=days, request_options=request_options)
        return _response.data


class AsyncCreditsBillingClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCreditsBillingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCreditsBillingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCreditsBillingClient
        """
        return self._raw_client

    async def get_credit_balance(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CreditAccountResponse:
        """
        Retrieve the current credit balance and account settings for the authenticated user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreditAccountResponse
            Successfully retrieved credit balance

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.credits_billing.get_credit_balance()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_credit_balance(request_options=request_options)
        return _response.data

    async def get_credit_transactions(
        self,
        *,
        skip: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        type: typing.Optional[TransactionType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreditTransactionListResponse:
        """
        Retrieve transaction history for the authenticated user with pagination and filtering.

        Parameters
        ----------
        skip : typing.Optional[int]
            Number of items to skip for pagination

        limit : typing.Optional[int]
            Maximum items to return (max: 100)

        type : typing.Optional[TransactionType]
            Filter by transaction type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreditTransactionListResponse
            Successfully retrieved transactions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.credits_billing.get_credit_transactions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_credit_transactions(
            skip=skip, limit=limit, type=type, request_options=request_options
        )
        return _response.data

    async def purchase_credits(
        self,
        *,
        amount: int,
        payment_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreditTransactionResponse:
        """
        Purchase credits via payment integration (Lemon Squeezy). This endpoint creates a transaction record.

        Parameters
        ----------
        amount : int
            Amount of credits to purchase

        payment_id : typing.Optional[str]
            Lemon Squeezy order ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreditTransactionResponse
            Credit purchase successful

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.credits_billing.purchase_credits(
                amount=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.purchase_credits(
            amount=amount, payment_id=payment_id, request_options=request_options
        )
        return _response.data

    async def get_credit_usage(
        self, *, days: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve usage statistics and metrics for the authenticated user over a specified period.

        Parameters
        ----------
        days : typing.Optional[int]
            Number of days to analyze (1-365)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successfully retrieved usage metrics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.credits_billing.get_credit_usage()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_credit_usage(days=days, request_options=request_options)
        return _response.data
