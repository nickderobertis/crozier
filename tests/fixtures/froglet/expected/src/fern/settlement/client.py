

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.stripe_webhook_response import StripeWebhookResponse
from .raw_client import AsyncRawSettlementClient, RawSettlementClient


OMIT = typing.cast(typing.Any, ...)


class SettlementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSettlementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSettlementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSettlementClient
        """
        return self._raw_client

    def stripe_webhook(
        self,
        *,
        stripe_signature: str,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StripeWebhookResponse:
        """
        Public Stripe webhook receiver for local/self-hosted Stripe MPP nodes. The route requires `FROGLET_STRIPE_WEBHOOK_SECRET`, verifies the raw request body against the `Stripe-Signature` header, and records each Stripe event id once so retries are idempotent. Use an HTTPS URL in Stripe test or live mode.

        Parameters
        ----------
        stripe_signature : str
            Stripe webhook signature header (`t=...,v1=...`).

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StripeWebhookResponse
            Event accepted or duplicate event ignored idempotently.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.settlement.stripe_webhook(
            stripe_signature="Stripe-Signature",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.stripe_webhook(
            stripe_signature=stripe_signature, request=request, request_options=request_options
        )
        return _response.data


class AsyncSettlementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSettlementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSettlementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSettlementClient
        """
        return self._raw_client

    async def stripe_webhook(
        self,
        *,
        stripe_signature: str,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StripeWebhookResponse:
        """
        Public Stripe webhook receiver for local/self-hosted Stripe MPP nodes. The route requires `FROGLET_STRIPE_WEBHOOK_SECRET`, verifies the raw request body against the `Stripe-Signature` header, and records each Stripe event id once so retries are idempotent. Use an HTTPS URL in Stripe test or live mode.

        Parameters
        ----------
        stripe_signature : str
            Stripe webhook signature header (`t=...,v1=...`).

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StripeWebhookResponse
            Event accepted or duplicate event ignored idempotently.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settlement.stripe_webhook(
                stripe_signature="Stripe-Signature",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stripe_webhook(
            stripe_signature=stripe_signature, request=request, request_options=request_options
        )
        return _response.data
