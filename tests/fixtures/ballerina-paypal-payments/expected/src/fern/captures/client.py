

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.capture2 import Capture2
from ..types.money import Money
from ..types.payment_instruction2 import PaymentInstruction2
from ..types.refund import Refund
from .raw_client import AsyncRawCapturesClient, RawCapturesClient


OMIT = typing.cast(typing.Any, ...)


class CapturesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCapturesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCapturesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCapturesClient
        """
        return self._raw_client

    def get(self, capture_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Capture2:
        """
        Shows details for a captured payment, by ID.

        Parameters
        ----------
        capture_id : str
            The PayPal-generated ID for the captured payment to refund.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Capture2
            A successful request returns the HTTP <code>200 OK</code> status code and a JSON response body that shows captured payment details.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.captures.get(
            capture_id="capture_id",
        )
        """
        _response = self._raw_client.get(capture_id, request_options=request_options)
        return _response.data

    def refund(
        self,
        capture_id: str,
        *,
        pay_pal_request_id: typing.Optional[str] = None,
        pay_pal_auth_assertion: typing.Optional[str] = None,
        amount: typing.Optional[Money] = OMIT,
        custom_id: typing.Optional[str] = OMIT,
        invoice_id: typing.Optional[str] = OMIT,
        note_to_payer: typing.Optional[str] = OMIT,
        payment_instruction: typing.Optional[PaymentInstruction2] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Refund:
        """
        Refunds a captured payment, by ID. For a full refund, include an empty payload in the JSON request body. For a partial refund, include an <code>amount</code> object in the JSON request body.

        Parameters
        ----------
        capture_id : str
            The PayPal-generated ID for the captured payment to refund.

        pay_pal_request_id : typing.Optional[str]
            The server stores keys for 45 days.

        pay_pal_auth_assertion : typing.Optional[str]
            An API-caller-provided JSON Web Token (JWT) assertion that identifies the merchant. For details, see [PayPal-Auth-Assertion](/docs/api/reference/api-requests/#paypal-auth-assertion).<blockquote><strong>Note:</strong>For three party transactions in which a partner is managing the API calls on behalf of a merchant, the partner must identify the merchant using either a PayPal-Auth-Assertion header or an access token with target_subject.</blockquote>

        amount : typing.Optional[Money]

        custom_id : typing.Optional[str]
            The API caller-provided external ID. Used to reconcile API caller-initiated transactions with PayPal transactions. Appears in transaction and settlement reports. The pattern is defined by an external party and supports Unicode.

        invoice_id : typing.Optional[str]
            The API caller-provided external invoice ID for this order. The pattern is defined by an external party and supports Unicode.

        note_to_payer : typing.Optional[str]
            The reason for the refund. Appears in both the payer's transaction history and the emails that the payer receives. The pattern is defined by an external party and supports Unicode.

        payment_instruction : typing.Optional[PaymentInstruction2]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Refund
            A successful request returns the HTTP <code>201 Created</code> status code and a JSON response body that shows refund details.

        Examples
        --------
        from fern import FernApi, Money, PaymentInstruction2, PlatformFee

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.captures.refund(
            capture_id="capture_id",
            amount=Money(
                currency_code="USD",
                value="10.00",
            ),
            invoice_id="INVOICE-123",
            note_to_payer="DefectiveProduct",
            payment_instruction=PaymentInstruction2(
                platform_fees=[
                    PlatformFee(
                        amount=Money(
                            currency_code="USD",
                            value="1.00",
                        ),
                    )
                ],
            ),
        )
        """
        _response = self._raw_client.refund(
            capture_id,
            pay_pal_request_id=pay_pal_request_id,
            pay_pal_auth_assertion=pay_pal_auth_assertion,
            amount=amount,
            custom_id=custom_id,
            invoice_id=invoice_id,
            note_to_payer=note_to_payer,
            payment_instruction=payment_instruction,
            request_options=request_options,
        )
        return _response.data


class AsyncCapturesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCapturesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCapturesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCapturesClient
        """
        return self._raw_client

    async def get(self, capture_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Capture2:
        """
        Shows details for a captured payment, by ID.

        Parameters
        ----------
        capture_id : str
            The PayPal-generated ID for the captured payment to refund.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Capture2
            A successful request returns the HTTP <code>200 OK</code> status code and a JSON response body that shows captured payment details.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.captures.get(
                capture_id="capture_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get(capture_id, request_options=request_options)
        return _response.data

    async def refund(
        self,
        capture_id: str,
        *,
        pay_pal_request_id: typing.Optional[str] = None,
        pay_pal_auth_assertion: typing.Optional[str] = None,
        amount: typing.Optional[Money] = OMIT,
        custom_id: typing.Optional[str] = OMIT,
        invoice_id: typing.Optional[str] = OMIT,
        note_to_payer: typing.Optional[str] = OMIT,
        payment_instruction: typing.Optional[PaymentInstruction2] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Refund:
        """
        Refunds a captured payment, by ID. For a full refund, include an empty payload in the JSON request body. For a partial refund, include an <code>amount</code> object in the JSON request body.

        Parameters
        ----------
        capture_id : str
            The PayPal-generated ID for the captured payment to refund.

        pay_pal_request_id : typing.Optional[str]
            The server stores keys for 45 days.

        pay_pal_auth_assertion : typing.Optional[str]
            An API-caller-provided JSON Web Token (JWT) assertion that identifies the merchant. For details, see [PayPal-Auth-Assertion](/docs/api/reference/api-requests/#paypal-auth-assertion).<blockquote><strong>Note:</strong>For three party transactions in which a partner is managing the API calls on behalf of a merchant, the partner must identify the merchant using either a PayPal-Auth-Assertion header or an access token with target_subject.</blockquote>

        amount : typing.Optional[Money]

        custom_id : typing.Optional[str]
            The API caller-provided external ID. Used to reconcile API caller-initiated transactions with PayPal transactions. Appears in transaction and settlement reports. The pattern is defined by an external party and supports Unicode.

        invoice_id : typing.Optional[str]
            The API caller-provided external invoice ID for this order. The pattern is defined by an external party and supports Unicode.

        note_to_payer : typing.Optional[str]
            The reason for the refund. Appears in both the payer's transaction history and the emails that the payer receives. The pattern is defined by an external party and supports Unicode.

        payment_instruction : typing.Optional[PaymentInstruction2]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Refund
            A successful request returns the HTTP <code>201 Created</code> status code and a JSON response body that shows refund details.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Money, PaymentInstruction2, PlatformFee

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.captures.refund(
                capture_id="capture_id",
                amount=Money(
                    currency_code="USD",
                    value="10.00",
                ),
                invoice_id="INVOICE-123",
                note_to_payer="DefectiveProduct",
                payment_instruction=PaymentInstruction2(
                    platform_fees=[
                        PlatformFee(
                            amount=Money(
                                currency_code="USD",
                                value="1.00",
                            ),
                        )
                    ],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.refund(
            capture_id,
            pay_pal_request_id=pay_pal_request_id,
            pay_pal_auth_assertion=pay_pal_auth_assertion,
            amount=amount,
            custom_id=custom_id,
            invoice_id=invoice_id,
            note_to_payer=note_to_payer,
            payment_instruction=payment_instruction,
            request_options=request_options,
        )
        return _response.data
