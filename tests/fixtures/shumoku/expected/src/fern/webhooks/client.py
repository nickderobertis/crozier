

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.webhook_health import WebhookHealth
from ..types.webhook_result import WebhookResult
from .raw_client import AsyncRawWebhooksClient, RawWebhooksClient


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

    def post_webhooks_by_type_by_id(
        self,
        type: str,
        id: str,
        *,
        request: typing.Dict[str, typing.Any],
        secret: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WebhookResult:
        """
        Parameters
        ----------
        type : str

        id : str

        request : typing.Dict[str, typing.Any]

        secret : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhookResult
            Webhook processed

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.webhooks.post_webhooks_by_type_by_id(
            type="type",
            id="id",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.post_webhooks_by_type_by_id(
            type, id, request=request, secret=secret, request_options=request_options
        )
        return _response.data

    def get_webhooks_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> WebhookHealth:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhookHealth
            Webhook ingress is healthy

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.webhooks.get_webhooks_health()
        """
        _response = self._raw_client.get_webhooks_health(request_options=request_options)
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

    async def post_webhooks_by_type_by_id(
        self,
        type: str,
        id: str,
        *,
        request: typing.Dict[str, typing.Any],
        secret: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WebhookResult:
        """
        Parameters
        ----------
        type : str

        id : str

        request : typing.Dict[str, typing.Any]

        secret : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhookResult
            Webhook processed

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.webhooks.post_webhooks_by_type_by_id(
                type="type",
                id="id",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_webhooks_by_type_by_id(
            type, id, request=request, secret=secret, request_options=request_options
        )
        return _response.data

    async def get_webhooks_health(self, *, request_options: typing.Optional[RequestOptions] = None) -> WebhookHealth:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhookHealth
            Webhook ingress is healthy

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.webhooks.get_webhooks_health()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_webhooks_health(request_options=request_options)
        return _response.data
