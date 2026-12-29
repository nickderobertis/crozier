

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.ach_bank_account import AchBankAccount
from ..types.address import Address
from ..types.card_details import CardDetails
from ..types.payment_method import PaymentMethod
from .raw_client import AsyncRawPaymentMethodsClient, RawPaymentMethodsClient
from .types.create_payment_method_request_type import CreatePaymentMethodRequestType


OMIT = typing.cast(typing.Any, ...)


class PaymentMethodsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPaymentMethodsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPaymentMethodsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPaymentMethodsClient
        """
        return self._raw_client

    def create_payment_method(
        self,
        *,
        type: CreatePaymentMethodRequestType,
        customer_id: str,
        card: typing.Optional[CardDetails] = OMIT,
        ach_bank_account: typing.Optional[AchBankAccount] = OMIT,
        billing_address: typing.Optional[Address] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaymentMethod:
        """
        Attaches a new payment method to a customer. Supports card, ACH bank account,
        and wire transfer instruments.

        Parameters
        ----------
        type : CreatePaymentMethodRequestType

        customer_id : str

        card : typing.Optional[CardDetails]

        ach_bank_account : typing.Optional[AchBankAccount]

        billing_address : typing.Optional[Address]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaymentMethod
            Payment method created

        Examples
        --------
        from fern.payment_methods import CreatePaymentMethodRequestType

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payment_methods.create_payment_method(
            type=CreatePaymentMethodRequestType.CARD,
            customer_id="customer_id",
        )
        """
        _response = self._raw_client.create_payment_method(
            type=type,
            customer_id=customer_id,
            card=card,
            ach_bank_account=ach_bank_account,
            billing_address=billing_address,
            request_options=request_options,
        )
        return _response.data


class AsyncPaymentMethodsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPaymentMethodsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPaymentMethodsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPaymentMethodsClient
        """
        return self._raw_client

    async def create_payment_method(
        self,
        *,
        type: CreatePaymentMethodRequestType,
        customer_id: str,
        card: typing.Optional[CardDetails] = OMIT,
        ach_bank_account: typing.Optional[AchBankAccount] = OMIT,
        billing_address: typing.Optional[Address] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaymentMethod:
        """
        Attaches a new payment method to a customer. Supports card, ACH bank account,
        and wire transfer instruments.

        Parameters
        ----------
        type : CreatePaymentMethodRequestType

        customer_id : str

        card : typing.Optional[CardDetails]

        ach_bank_account : typing.Optional[AchBankAccount]

        billing_address : typing.Optional[Address]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaymentMethod
            Payment method created

        Examples
        --------
        import asyncio

        from fern.payment_methods import CreatePaymentMethodRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payment_methods.create_payment_method(
                type=CreatePaymentMethodRequestType.CARD,
                customer_id="customer_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_payment_method(
            type=type,
            customer_id=customer_id,
            card=card,
            ach_bank_account=ach_bank_account,
            billing_address=billing_address,
            request_options=request_options,
        )
        return _response.data
