

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.ach_details import AchDetails
from ..types.charge import Charge
from ..types.charge_list import ChargeList
from ..types.three_d_secure_request import ThreeDSecureRequest
from .raw_client import AsyncRawChargesClient, RawChargesClient
from .types.cancel_charge_request_reason import CancelChargeRequestReason
from .types.create_charge_request_capture_method import CreateChargeRequestCaptureMethod
from .types.create_charge_request_currency import CreateChargeRequestCurrency
from .types.create_charge_request_rail import CreateChargeRequestRail
from .types.list_charges_request_status import ListChargesRequestStatus


OMIT = typing.cast(typing.Any, ...)


class ChargesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawChargesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawChargesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawChargesClient
        """
        return self._raw_client

    def list_charges(
        self,
        *,
        limit: typing.Optional[int] = None,
        starting_after: typing.Optional[str] = None,
        ending_before: typing.Optional[str] = None,
        status: typing.Optional[ListChargesRequestStatus] = None,
        customer_id: typing.Optional[str] = None,
        created_gte: typing.Optional[dt.datetime] = None,
        created_lte: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ChargeList:
        """
        Returns a paginated list of charges, sorted by creation date (newest first).

        Parameters
        ----------
        limit : typing.Optional[int]
            Number of results per page (1-100)

        starting_after : typing.Optional[str]
            Cursor for forward pagination. Pass the `id` of the last item in the previous page.

        ending_before : typing.Optional[str]
            Cursor for backward pagination.

        status : typing.Optional[ListChargesRequestStatus]
            Filter by charge status

        customer_id : typing.Optional[str]
            Filter by customer

        created_gte : typing.Optional[dt.datetime]
            Filter: created at or after this timestamp (ISO 8601)

        created_lte : typing.Optional[dt.datetime]
            Filter: created at or before this timestamp (ISO 8601)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChargeList
            Paginated list of charges

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.charges.list_charges()
        """
        _response = self._raw_client.list_charges(
            limit=limit,
            starting_after=starting_after,
            ending_before=ending_before,
            status=status,
            customer_id=customer_id,
            created_gte=created_gte,
            created_lte=created_lte,
            request_options=request_options,
        )
        return _response.data

    def create_charge(
        self,
        *,
        amount: int,
        currency: CreateChargeRequestCurrency,
        payment_method_id: str,
        idempotency_key: typing.Optional[str] = None,
        customer_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        rail: typing.Optional[CreateChargeRequestRail] = OMIT,
        capture_method: typing.Optional[CreateChargeRequestCaptureMethod] = OMIT,
        ach_details: typing.Optional[AchDetails] = OMIT,
        three_d_secure: typing.Optional[ThreeDSecureRequest] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Charge:
        """
        Initiate a payment charge against a customer's payment method.

        Charges are processed asynchronously for ACH and wire rails, and synchronously
        for card and RTP/FedNow rails. Use webhooks or polling to track status changes.

        Parameters
        ----------
        amount : int
            Amount in the smallest currency unit (e.g., cents for USD). $50.00 = 5000.

        currency : CreateChargeRequestCurrency
            Three-letter ISO 4217 currency code

        payment_method_id : str
            ID of the payment method to charge

        idempotency_key : typing.Optional[str]
            Unique key to ensure idempotent requests. Use a UUID v4.
            Requests with the same key within 24 hours return the cached response.

        customer_id : typing.Optional[str]
            ID of the customer (required if payment method is not tokenized)

        description : typing.Optional[str]
            Arbitrary description for your records

        rail : typing.Optional[CreateChargeRequestRail]
            Payment rail. Auto-detected from payment method if omitted.

        capture_method : typing.Optional[CreateChargeRequestCaptureMethod]
            `automatic` — Charge is captured immediately.
            `manual` — Authorize only; call `/charges/{id}/capture` to capture.

        ach_details : typing.Optional[AchDetails]

        three_d_secure : typing.Optional[ThreeDSecureRequest]

        metadata : typing.Optional[typing.Dict[str, str]]
            Up to 20 key-value pairs for your use. Keys max 40 chars, values max 500 chars.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Charge
            Charge created

        Examples
        --------
        from fern.charges import CreateChargeRequestCurrency

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.charges.create_charge(
            idempotency_key="550e8400-e29b-41d4-a716-446655440000",
            amount=5000,
            currency=CreateChargeRequestCurrency.USD,
            payment_method_id="pm_card_4242424242424242",
            customer_id="cus_9f8a7b6c",
            description="Annual subscription renewal",
            metadata={"order_id": "ORD-2026-001", "invoice_ref": "INV-44821"},
        )
        """
        _response = self._raw_client.create_charge(
            amount=amount,
            currency=currency,
            payment_method_id=payment_method_id,
            idempotency_key=idempotency_key,
            customer_id=customer_id,
            description=description,
            rail=rail,
            capture_method=capture_method,
            ach_details=ach_details,
            three_d_secure=three_d_secure,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    def get_charge(self, charge_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Charge:
        """
        Retrieves the details of an existing charge by its unique identifier.

        Parameters
        ----------
        charge_id : str
            Unique identifier for the charge

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Charge
            Charge details

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.charges.get_charge(
            charge_id="ch_1a2b3c4d5e6f",
        )
        """
        _response = self._raw_client.get_charge(charge_id, request_options=request_options)
        return _response.data

    def capture_charge(
        self,
        charge_id: str,
        *,
        amount: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Charge:
        """
        Captures a previously authorized charge. Only applicable when `capture_method`
        was set to `manual` during charge creation. Must be captured within 7 days
        of authorization, or the authorization expires.

        Parameters
        ----------
        charge_id : str
            Unique identifier for the charge

        amount : typing.Optional[int]
            Amount to capture in the smallest currency unit (e.g., cents).
            Must be less than or equal to the authorized amount.
            If omitted, the full authorized amount is captured.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Charge
            Charge captured

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.charges.capture_charge(
            charge_id="ch_1a2b3c4d5e6f",
        )
        """
        _response = self._raw_client.capture_charge(charge_id, amount=amount, request_options=request_options)
        return _response.data

    def cancel_charge(
        self,
        charge_id: str,
        *,
        reason: typing.Optional[CancelChargeRequestReason] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Charge:
        """
        Cancels a charge that has not yet been captured or settled.
        For ACH charges, cancellation is only possible before the batch
        submission window closes (typically 4:00 PM ET).

        Parameters
        ----------
        charge_id : str
            Unique identifier for the charge

        reason : typing.Optional[CancelChargeRequestReason]
            Reason for cancellation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Charge
            Charge canceled

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.charges.cancel_charge(
            charge_id="ch_1a2b3c4d5e6f",
        )
        """
        _response = self._raw_client.cancel_charge(charge_id, reason=reason, request_options=request_options)
        return _response.data


class AsyncChargesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawChargesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawChargesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawChargesClient
        """
        return self._raw_client

    async def list_charges(
        self,
        *,
        limit: typing.Optional[int] = None,
        starting_after: typing.Optional[str] = None,
        ending_before: typing.Optional[str] = None,
        status: typing.Optional[ListChargesRequestStatus] = None,
        customer_id: typing.Optional[str] = None,
        created_gte: typing.Optional[dt.datetime] = None,
        created_lte: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ChargeList:
        """
        Returns a paginated list of charges, sorted by creation date (newest first).

        Parameters
        ----------
        limit : typing.Optional[int]
            Number of results per page (1-100)

        starting_after : typing.Optional[str]
            Cursor for forward pagination. Pass the `id` of the last item in the previous page.

        ending_before : typing.Optional[str]
            Cursor for backward pagination.

        status : typing.Optional[ListChargesRequestStatus]
            Filter by charge status

        customer_id : typing.Optional[str]
            Filter by customer

        created_gte : typing.Optional[dt.datetime]
            Filter: created at or after this timestamp (ISO 8601)

        created_lte : typing.Optional[dt.datetime]
            Filter: created at or before this timestamp (ISO 8601)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChargeList
            Paginated list of charges

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.charges.list_charges()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_charges(
            limit=limit,
            starting_after=starting_after,
            ending_before=ending_before,
            status=status,
            customer_id=customer_id,
            created_gte=created_gte,
            created_lte=created_lte,
            request_options=request_options,
        )
        return _response.data

    async def create_charge(
        self,
        *,
        amount: int,
        currency: CreateChargeRequestCurrency,
        payment_method_id: str,
        idempotency_key: typing.Optional[str] = None,
        customer_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        rail: typing.Optional[CreateChargeRequestRail] = OMIT,
        capture_method: typing.Optional[CreateChargeRequestCaptureMethod] = OMIT,
        ach_details: typing.Optional[AchDetails] = OMIT,
        three_d_secure: typing.Optional[ThreeDSecureRequest] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Charge:
        """
        Initiate a payment charge against a customer's payment method.

        Charges are processed asynchronously for ACH and wire rails, and synchronously
        for card and RTP/FedNow rails. Use webhooks or polling to track status changes.

        Parameters
        ----------
        amount : int
            Amount in the smallest currency unit (e.g., cents for USD). $50.00 = 5000.

        currency : CreateChargeRequestCurrency
            Three-letter ISO 4217 currency code

        payment_method_id : str
            ID of the payment method to charge

        idempotency_key : typing.Optional[str]
            Unique key to ensure idempotent requests. Use a UUID v4.
            Requests with the same key within 24 hours return the cached response.

        customer_id : typing.Optional[str]
            ID of the customer (required if payment method is not tokenized)

        description : typing.Optional[str]
            Arbitrary description for your records

        rail : typing.Optional[CreateChargeRequestRail]
            Payment rail. Auto-detected from payment method if omitted.

        capture_method : typing.Optional[CreateChargeRequestCaptureMethod]
            `automatic` — Charge is captured immediately.
            `manual` — Authorize only; call `/charges/{id}/capture` to capture.

        ach_details : typing.Optional[AchDetails]

        three_d_secure : typing.Optional[ThreeDSecureRequest]

        metadata : typing.Optional[typing.Dict[str, str]]
            Up to 20 key-value pairs for your use. Keys max 40 chars, values max 500 chars.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Charge
            Charge created

        Examples
        --------
        import asyncio

        from fern.charges import CreateChargeRequestCurrency

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.charges.create_charge(
                idempotency_key="550e8400-e29b-41d4-a716-446655440000",
                amount=5000,
                currency=CreateChargeRequestCurrency.USD,
                payment_method_id="pm_card_4242424242424242",
                customer_id="cus_9f8a7b6c",
                description="Annual subscription renewal",
                metadata={"order_id": "ORD-2026-001", "invoice_ref": "INV-44821"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_charge(
            amount=amount,
            currency=currency,
            payment_method_id=payment_method_id,
            idempotency_key=idempotency_key,
            customer_id=customer_id,
            description=description,
            rail=rail,
            capture_method=capture_method,
            ach_details=ach_details,
            three_d_secure=three_d_secure,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    async def get_charge(self, charge_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Charge:
        """
        Retrieves the details of an existing charge by its unique identifier.

        Parameters
        ----------
        charge_id : str
            Unique identifier for the charge

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Charge
            Charge details

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.charges.get_charge(
                charge_id="ch_1a2b3c4d5e6f",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_charge(charge_id, request_options=request_options)
        return _response.data

    async def capture_charge(
        self,
        charge_id: str,
        *,
        amount: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Charge:
        """
        Captures a previously authorized charge. Only applicable when `capture_method`
        was set to `manual` during charge creation. Must be captured within 7 days
        of authorization, or the authorization expires.

        Parameters
        ----------
        charge_id : str
            Unique identifier for the charge

        amount : typing.Optional[int]
            Amount to capture in the smallest currency unit (e.g., cents).
            Must be less than or equal to the authorized amount.
            If omitted, the full authorized amount is captured.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Charge
            Charge captured

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.charges.capture_charge(
                charge_id="ch_1a2b3c4d5e6f",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.capture_charge(charge_id, amount=amount, request_options=request_options)
        return _response.data

    async def cancel_charge(
        self,
        charge_id: str,
        *,
        reason: typing.Optional[CancelChargeRequestReason] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Charge:
        """
        Cancels a charge that has not yet been captured or settled.
        For ACH charges, cancellation is only possible before the batch
        submission window closes (typically 4:00 PM ET).

        Parameters
        ----------
        charge_id : str
            Unique identifier for the charge

        reason : typing.Optional[CancelChargeRequestReason]
            Reason for cancellation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Charge
            Charge canceled

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.charges.cancel_charge(
                charge_id="ch_1a2b3c4d5e6f",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_charge(charge_id, reason=reason, request_options=request_options)
        return _response.data
