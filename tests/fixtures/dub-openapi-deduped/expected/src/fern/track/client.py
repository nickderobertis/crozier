

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawTrackClient, RawTrackClient
from .types.track_lead_response import TrackLeadResponse
from .types.track_sale_request_payment_processor import TrackSaleRequestPaymentProcessor
from .types.track_sale_response import TrackSaleResponse


OMIT = typing.cast(typing.Any, ...)


class TrackClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTrackClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTrackClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTrackClient
        """
        return self._raw_client

    def lead(
        self,
        *,
        click_id: str,
        event_name: str,
        external_id: typing.Optional[str] = OMIT,
        customer_id: typing.Optional[str] = OMIT,
        customer_name: typing.Optional[str] = OMIT,
        customer_email: typing.Optional[str] = OMIT,
        customer_avatar: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TrackLeadResponse:
        """
        Track a lead for a short link.

        Parameters
        ----------
        click_id : str
            The ID of the click in th Dub. You can read this value from `dub_id` cookie.

        event_name : str
            The name of the event to track.

        external_id : typing.Optional[str]
            This is the unique identifier for the customer in the client's app. This is used to track the customer's journey.

        customer_id : typing.Optional[str]
            This is the unique identifier for the customer in the client's app. This is used to track the customer's journey.

        customer_name : typing.Optional[str]
            Name of the customer in the client's app.

        customer_email : typing.Optional[str]
            Email of the customer in the client's app.

        customer_avatar : typing.Optional[str]
            Avatar of the customer in the client's app.

        metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Additional metadata to be stored with the lead event

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrackLeadResponse
            A lead was tracked.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.track.lead(
            click_id="clickId",
            event_name="Sign up",
        )
        """
        _response = self._raw_client.lead(
            click_id=click_id,
            event_name=event_name,
            external_id=external_id,
            customer_id=customer_id,
            customer_name=customer_name,
            customer_email=customer_email,
            customer_avatar=customer_avatar,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    def sale(
        self,
        *,
        amount: int,
        payment_processor: TrackSaleRequestPaymentProcessor,
        external_id: typing.Optional[str] = OMIT,
        customer_id: typing.Optional[str] = OMIT,
        event_name: typing.Optional[str] = OMIT,
        invoice_id: typing.Optional[str] = OMIT,
        currency: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TrackSaleResponse:
        """
        Track a sale for a short link.

        Parameters
        ----------
        amount : int
            The amount of the sale. Should be passed in cents.

        payment_processor : TrackSaleRequestPaymentProcessor
            The payment processor via which the sale was made.

        external_id : typing.Optional[str]
            This is the unique identifier for the customer in the client's app. This is used to track the customer's journey.

        customer_id : typing.Optional[str]
            This is the unique identifier for the customer in the client's app. This is used to track the customer's journey.

        event_name : typing.Optional[str]
            The name of the sale event. It can be used to track different types of event for example 'Purchase', 'Upgrade', 'Payment', etc.

        invoice_id : typing.Optional[str]
            The invoice ID of the sale.

        currency : typing.Optional[str]
            The currency of the sale. Accepts ISO 4217 currency codes.

        metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Additional metadata to be stored with the sale event.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrackSaleResponse
            A sale was tracked.

        Examples
        --------
        from fern.track import TrackSaleRequestPaymentProcessor

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.track.sale(
            amount=1,
            payment_processor=TrackSaleRequestPaymentProcessor.STRIPE,
        )
        """
        _response = self._raw_client.sale(
            amount=amount,
            payment_processor=payment_processor,
            external_id=external_id,
            customer_id=customer_id,
            event_name=event_name,
            invoice_id=invoice_id,
            currency=currency,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data


class AsyncTrackClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTrackClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTrackClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTrackClient
        """
        return self._raw_client

    async def lead(
        self,
        *,
        click_id: str,
        event_name: str,
        external_id: typing.Optional[str] = OMIT,
        customer_id: typing.Optional[str] = OMIT,
        customer_name: typing.Optional[str] = OMIT,
        customer_email: typing.Optional[str] = OMIT,
        customer_avatar: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TrackLeadResponse:
        """
        Track a lead for a short link.

        Parameters
        ----------
        click_id : str
            The ID of the click in th Dub. You can read this value from `dub_id` cookie.

        event_name : str
            The name of the event to track.

        external_id : typing.Optional[str]
            This is the unique identifier for the customer in the client's app. This is used to track the customer's journey.

        customer_id : typing.Optional[str]
            This is the unique identifier for the customer in the client's app. This is used to track the customer's journey.

        customer_name : typing.Optional[str]
            Name of the customer in the client's app.

        customer_email : typing.Optional[str]
            Email of the customer in the client's app.

        customer_avatar : typing.Optional[str]
            Avatar of the customer in the client's app.

        metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Additional metadata to be stored with the lead event

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrackLeadResponse
            A lead was tracked.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.track.lead(
                click_id="clickId",
                event_name="Sign up",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.lead(
            click_id=click_id,
            event_name=event_name,
            external_id=external_id,
            customer_id=customer_id,
            customer_name=customer_name,
            customer_email=customer_email,
            customer_avatar=customer_avatar,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data

    async def sale(
        self,
        *,
        amount: int,
        payment_processor: TrackSaleRequestPaymentProcessor,
        external_id: typing.Optional[str] = OMIT,
        customer_id: typing.Optional[str] = OMIT,
        event_name: typing.Optional[str] = OMIT,
        invoice_id: typing.Optional[str] = OMIT,
        currency: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TrackSaleResponse:
        """
        Track a sale for a short link.

        Parameters
        ----------
        amount : int
            The amount of the sale. Should be passed in cents.

        payment_processor : TrackSaleRequestPaymentProcessor
            The payment processor via which the sale was made.

        external_id : typing.Optional[str]
            This is the unique identifier for the customer in the client's app. This is used to track the customer's journey.

        customer_id : typing.Optional[str]
            This is the unique identifier for the customer in the client's app. This is used to track the customer's journey.

        event_name : typing.Optional[str]
            The name of the sale event. It can be used to track different types of event for example 'Purchase', 'Upgrade', 'Payment', etc.

        invoice_id : typing.Optional[str]
            The invoice ID of the sale.

        currency : typing.Optional[str]
            The currency of the sale. Accepts ISO 4217 currency codes.

        metadata : typing.Optional[typing.Dict[str, typing.Any]]
            Additional metadata to be stored with the sale event.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TrackSaleResponse
            A sale was tracked.

        Examples
        --------
        import asyncio

        from fern.track import TrackSaleRequestPaymentProcessor

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.track.sale(
                amount=1,
                payment_processor=TrackSaleRequestPaymentProcessor.STRIPE,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sale(
            amount=amount,
            payment_processor=payment_processor,
            external_id=external_id,
            customer_id=customer_id,
            event_name=event_name,
            invoice_id=invoice_id,
            currency=currency,
            metadata=metadata,
            request_options=request_options,
        )
        return _response.data
