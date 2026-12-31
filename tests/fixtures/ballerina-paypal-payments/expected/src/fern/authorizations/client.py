

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.authorization2 import Authorization2
from ..types.capture2 import Capture2
from ..types.money import Money
from ..types.payment_instruction import PaymentInstruction
from .raw_client import AsyncRawAuthorizationsClient, RawAuthorizationsClient


OMIT = typing.cast(typing.Any, ...)


class AuthorizationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAuthorizationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAuthorizationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAuthorizationsClient
        """
        return self._raw_client

    def get(self, authorization_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Authorization2:
        """
        Shows details for an authorized payment, by ID.

        Parameters
        ----------
        authorization_id : str
            The PayPal-generated ID for the authorized payment to void.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Authorization2
            A successful request returns the HTTP <code>200 OK</code> status code and a JSON response body that shows authorization details.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.authorizations.get(
            authorization_id="authorization_id",
        )
        """
        _response = self._raw_client.get(authorization_id, request_options=request_options)
        return _response.data

    def capture(
        self,
        authorization_id: str,
        *,
        pay_pal_request_id: typing.Optional[str] = None,
        invoice_id: typing.Optional[str] = OMIT,
        note_to_payer: typing.Optional[str] = OMIT,
        amount: typing.Optional[Money] = OMIT,
        final_capture: typing.Optional[bool] = OMIT,
        payment_instruction: typing.Optional[PaymentInstruction] = OMIT,
        soft_descriptor: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Capture2:
        """
        Captures an authorized payment, by ID.

        Parameters
        ----------
        authorization_id : str
            The PayPal-generated ID for the authorized payment to void.

        pay_pal_request_id : typing.Optional[str]
            The server stores keys for 45 days.

        invoice_id : typing.Optional[str]
            The API caller-provided external invoice number for this order. Appears in both the payer's transaction history and the emails that the payer receives.

        note_to_payer : typing.Optional[str]
            An informational note about this settlement. Appears in both the payer's transaction history and the emails that the payer receives.

        amount : typing.Optional[Money]

        final_capture : typing.Optional[bool]
            Indicates whether you can make additional captures against the authorized payment. Set to `true` if you do not intend to capture additional payments against the authorization. Set to `false` if you intend to capture additional payments against the authorization.

        payment_instruction : typing.Optional[PaymentInstruction]

        soft_descriptor : typing.Optional[str]
            The payment descriptor on the payer's account statement.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Capture2
            A successful request returns the HTTP <code>201 Created</code> status code and a JSON response body that shows captured payment details.

        Examples
        --------
        from fern import FernApi, Money

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.authorizations.capture(
            authorization_id="authorization_id",
            amount=Money(
                currency_code="USD",
                value="10.99",
            ),
            invoice_id="INVOICE-123",
            final_capture=True,
            note_to_payer="If the ordered color is not available, we will substitute with a different color free of charge.",
            soft_descriptor="Bob's Custom Sweaters",
        )
        """
        _response = self._raw_client.capture(
            authorization_id,
            pay_pal_request_id=pay_pal_request_id,
            invoice_id=invoice_id,
            note_to_payer=note_to_payer,
            amount=amount,
            final_capture=final_capture,
            payment_instruction=payment_instruction,
            soft_descriptor=soft_descriptor,
            request_options=request_options,
        )
        return _response.data

    def reauthorize(
        self,
        authorization_id: str,
        *,
        pay_pal_request_id: typing.Optional[str] = None,
        amount: typing.Optional[Money] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Authorization2:
        """
        Reauthorizes an authorized PayPal account payment, by ID. To ensure that funds are still available, reauthorize a payment after its initial three-day honor period expires. Within the 29-day authorization period, you can issue multiple re-authorizations after the honor period expires.<br/><br/>If 30 days have transpired since the date of the original authorization, you must create an authorized payment instead of reauthorizing the original authorized payment.<br/><br/>A reauthorized payment itself has a new honor period of three days.<br/><br/>You can reauthorize an authorized payment from 4 to 29 days after the 3-day honor period. The allowed amount depends on context and geography, for example in US it is up to 115% of the original authorized amount, not to exceed an increase of $75 USD.<br/><br/>Supports only the `amount` request parameter.<blockquote><strong>Note:</strong> This request is currently not supported for Partner use cases.</blockquote>

        Parameters
        ----------
        authorization_id : str
            The PayPal-generated ID for the authorized payment to void.

        pay_pal_request_id : typing.Optional[str]
            The server stores keys for 45 days.

        amount : typing.Optional[Money]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Authorization2
            A successful request returns the HTTP <code>201 Created</code> status code and a JSON response body that shows the reauthorized payment details.

        Examples
        --------
        from fern import FernApi, Money

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.authorizations.reauthorize(
            authorization_id="authorization_id",
            amount=Money(
                currency_code="USD",
                value="10.99",
            ),
        )
        """
        _response = self._raw_client.reauthorize(
            authorization_id, pay_pal_request_id=pay_pal_request_id, amount=amount, request_options=request_options
        )
        return _response.data

    def void(
        self,
        authorization_id: str,
        *,
        pay_pal_auth_assertion: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[Authorization2]:
        """
        Voids, or cancels, an authorized payment, by ID. You cannot void an authorized payment that has been fully captured.

        Parameters
        ----------
        authorization_id : str
            The PayPal-generated ID for the authorized payment to void.

        pay_pal_auth_assertion : typing.Optional[str]
            An API-caller-provided JSON Web Token (JWT) assertion that identifies the merchant. For details, see [PayPal-Auth-Assertion](/docs/api/reference/api-requests/#paypal-auth-assertion).<blockquote><strong>Note:</strong>For three party transactions in which a partner is managing the API calls on behalf of a merchant, the partner must identify the merchant using either a PayPal-Auth-Assertion header or an access token with target_subject.</blockquote>

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[Authorization2]
            A successful request returns the HTTP <code>200 OK</code> status code and a JSON response body that shows authorization details. This response is returned when the Prefer header is set to return=representation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.authorizations.void(
            authorization_id="authorization_id",
        )
        """
        _response = self._raw_client.void(
            authorization_id, pay_pal_auth_assertion=pay_pal_auth_assertion, request_options=request_options
        )
        return _response.data


class AsyncAuthorizationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAuthorizationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAuthorizationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAuthorizationsClient
        """
        return self._raw_client

    async def get(
        self, authorization_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Authorization2:
        """
        Shows details for an authorized payment, by ID.

        Parameters
        ----------
        authorization_id : str
            The PayPal-generated ID for the authorized payment to void.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Authorization2
            A successful request returns the HTTP <code>200 OK</code> status code and a JSON response body that shows authorization details.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authorizations.get(
                authorization_id="authorization_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get(authorization_id, request_options=request_options)
        return _response.data

    async def capture(
        self,
        authorization_id: str,
        *,
        pay_pal_request_id: typing.Optional[str] = None,
        invoice_id: typing.Optional[str] = OMIT,
        note_to_payer: typing.Optional[str] = OMIT,
        amount: typing.Optional[Money] = OMIT,
        final_capture: typing.Optional[bool] = OMIT,
        payment_instruction: typing.Optional[PaymentInstruction] = OMIT,
        soft_descriptor: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Capture2:
        """
        Captures an authorized payment, by ID.

        Parameters
        ----------
        authorization_id : str
            The PayPal-generated ID for the authorized payment to void.

        pay_pal_request_id : typing.Optional[str]
            The server stores keys for 45 days.

        invoice_id : typing.Optional[str]
            The API caller-provided external invoice number for this order. Appears in both the payer's transaction history and the emails that the payer receives.

        note_to_payer : typing.Optional[str]
            An informational note about this settlement. Appears in both the payer's transaction history and the emails that the payer receives.

        amount : typing.Optional[Money]

        final_capture : typing.Optional[bool]
            Indicates whether you can make additional captures against the authorized payment. Set to `true` if you do not intend to capture additional payments against the authorization. Set to `false` if you intend to capture additional payments against the authorization.

        payment_instruction : typing.Optional[PaymentInstruction]

        soft_descriptor : typing.Optional[str]
            The payment descriptor on the payer's account statement.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Capture2
            A successful request returns the HTTP <code>201 Created</code> status code and a JSON response body that shows captured payment details.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Money

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authorizations.capture(
                authorization_id="authorization_id",
                amount=Money(
                    currency_code="USD",
                    value="10.99",
                ),
                invoice_id="INVOICE-123",
                final_capture=True,
                note_to_payer="If the ordered color is not available, we will substitute with a different color free of charge.",
                soft_descriptor="Bob's Custom Sweaters",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.capture(
            authorization_id,
            pay_pal_request_id=pay_pal_request_id,
            invoice_id=invoice_id,
            note_to_payer=note_to_payer,
            amount=amount,
            final_capture=final_capture,
            payment_instruction=payment_instruction,
            soft_descriptor=soft_descriptor,
            request_options=request_options,
        )
        return _response.data

    async def reauthorize(
        self,
        authorization_id: str,
        *,
        pay_pal_request_id: typing.Optional[str] = None,
        amount: typing.Optional[Money] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Authorization2:
        """
        Reauthorizes an authorized PayPal account payment, by ID. To ensure that funds are still available, reauthorize a payment after its initial three-day honor period expires. Within the 29-day authorization period, you can issue multiple re-authorizations after the honor period expires.<br/><br/>If 30 days have transpired since the date of the original authorization, you must create an authorized payment instead of reauthorizing the original authorized payment.<br/><br/>A reauthorized payment itself has a new honor period of three days.<br/><br/>You can reauthorize an authorized payment from 4 to 29 days after the 3-day honor period. The allowed amount depends on context and geography, for example in US it is up to 115% of the original authorized amount, not to exceed an increase of $75 USD.<br/><br/>Supports only the `amount` request parameter.<blockquote><strong>Note:</strong> This request is currently not supported for Partner use cases.</blockquote>

        Parameters
        ----------
        authorization_id : str
            The PayPal-generated ID for the authorized payment to void.

        pay_pal_request_id : typing.Optional[str]
            The server stores keys for 45 days.

        amount : typing.Optional[Money]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Authorization2
            A successful request returns the HTTP <code>201 Created</code> status code and a JSON response body that shows the reauthorized payment details.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Money

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authorizations.reauthorize(
                authorization_id="authorization_id",
                amount=Money(
                    currency_code="USD",
                    value="10.99",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reauthorize(
            authorization_id, pay_pal_request_id=pay_pal_request_id, amount=amount, request_options=request_options
        )
        return _response.data

    async def void(
        self,
        authorization_id: str,
        *,
        pay_pal_auth_assertion: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Optional[Authorization2]:
        """
        Voids, or cancels, an authorized payment, by ID. You cannot void an authorized payment that has been fully captured.

        Parameters
        ----------
        authorization_id : str
            The PayPal-generated ID for the authorized payment to void.

        pay_pal_auth_assertion : typing.Optional[str]
            An API-caller-provided JSON Web Token (JWT) assertion that identifies the merchant. For details, see [PayPal-Auth-Assertion](/docs/api/reference/api-requests/#paypal-auth-assertion).<blockquote><strong>Note:</strong>For three party transactions in which a partner is managing the API calls on behalf of a merchant, the partner must identify the merchant using either a PayPal-Auth-Assertion header or an access token with target_subject.</blockquote>

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Optional[Authorization2]
            A successful request returns the HTTP <code>200 OK</code> status code and a JSON response body that shows authorization details. This response is returned when the Prefer header is set to return=representation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.authorizations.void(
                authorization_id="authorization_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.void(
            authorization_id, pay_pal_auth_assertion=pay_pal_auth_assertion, request_options=request_options
        )
        return _response.data
