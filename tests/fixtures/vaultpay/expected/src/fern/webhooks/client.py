

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawWebhooksClient, RawWebhooksClient
from .types.create_webhook_endpoint_request_events_item import CreateWebhookEndpointRequestEventsItem
from .types.create_webhook_endpoint_response import CreateWebhookEndpointResponse


OMIT = typing.cast(typing.Any, ...)


class WebhooksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWebhooksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWebhooksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWebhooksClient
        """
        return self._raw_client

    def create_webhook_endpoint(
        self,
        *,
        url: str,
        events: typing.Sequence[CreateWebhookEndpointRequestEventsItem],
        description: typing.Optional[str] = OMIT,
        secret: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateWebhookEndpointResponse:
        """
        Register a URL to receive event notifications. VaultPay signs all webhook
        payloads with HMAC-SHA256. See the [Webhook Verification Guide](#) for details.

        **Retry policy:** Failed deliveries are retried up to 5 times with exponential
        backoff (1min, 5min, 30min, 2hr, 24hr).

        Parameters
        ----------
        url : str
            The HTTPS URL that will receive webhook events

        events : typing.Sequence[CreateWebhookEndpointRequestEventsItem]
            List of event types to subscribe to. Use `["*"]` for all events.

        description : typing.Optional[str]
            Optional description for this endpoint

        secret : typing.Optional[str]
            Optional custom signing secret. If omitted, VaultPay generates one.
            Must be at least 32 characters.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateWebhookEndpointResponse
            Webhook endpoint created

        Examples
        --------
        from fern.webhooks import CreateWebhookEndpointRequestEventsItem

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.webhooks.create_webhook_endpoint(
            url="https://example.com/webhooks/vaultpay",
            events=[CreateWebhookEndpointRequestEventsItem.CHARGE_CREATED],
        )
        """
        _response = self._raw_client.create_webhook_endpoint(
            url=url, events=events, description=description, secret=secret, request_options=request_options
        )
        return _response.data


class AsyncWebhooksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWebhooksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWebhooksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWebhooksClient
        """
        return self._raw_client

    async def create_webhook_endpoint(
        self,
        *,
        url: str,
        events: typing.Sequence[CreateWebhookEndpointRequestEventsItem],
        description: typing.Optional[str] = OMIT,
        secret: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateWebhookEndpointResponse:
        """
        Register a URL to receive event notifications. VaultPay signs all webhook
        payloads with HMAC-SHA256. See the [Webhook Verification Guide](#) for details.

        **Retry policy:** Failed deliveries are retried up to 5 times with exponential
        backoff (1min, 5min, 30min, 2hr, 24hr).

        Parameters
        ----------
        url : str
            The HTTPS URL that will receive webhook events

        events : typing.Sequence[CreateWebhookEndpointRequestEventsItem]
            List of event types to subscribe to. Use `["*"]` for all events.

        description : typing.Optional[str]
            Optional description for this endpoint

        secret : typing.Optional[str]
            Optional custom signing secret. If omitted, VaultPay generates one.
            Must be at least 32 characters.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateWebhookEndpointResponse
            Webhook endpoint created

        Examples
        --------
        import asyncio

        from fern.webhooks import CreateWebhookEndpointRequestEventsItem

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.webhooks.create_webhook_endpoint(
                url="https://example.com/webhooks/vaultpay",
                events=[CreateWebhookEndpointRequestEventsItem.CHARGE_CREATED],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_webhook_endpoint(
            url=url, events=events, description=description, secret=secret, request_options=request_options
        )
        return _response.data
