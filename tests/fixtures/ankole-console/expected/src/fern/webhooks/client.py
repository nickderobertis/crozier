

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.webhook_endpoint_list_response import WebhookEndpointListResponse
from ..types.webhook_endpoint_response import WebhookEndpointResponse
from .raw_client import AsyncRawWebhooksClient, RawWebhooksClient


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

    def ankole_web_webhook_endpoint_controller_index(
        self, *, agent: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> WebhookEndpointListResponse:
        """
        Parameters
        ----------
        agent : typing.Optional[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhookEndpointListResponse
            Webhook endpoints

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.webhooks.ankole_web_webhook_endpoint_controller_index()
        """
        _response = self._raw_client.ankole_web_webhook_endpoint_controller_index(
            agent=agent, request_options=request_options
        )
        return _response.data

    def ankole_web_webhook_endpoint_controller_delete(
        self, agent_uid: str, webhook_endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WebhookEndpointResponse:
        """
        Parameters
        ----------
        agent_uid : str


        webhook_endpoint_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhookEndpointResponse
            Webhook endpoint

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.webhooks.ankole_web_webhook_endpoint_controller_delete(
            agent_uid="agent_uid",
            webhook_endpoint_id="webhook_endpoint_id",
        )
        """
        _response = self._raw_client.ankole_web_webhook_endpoint_controller_delete(
            agent_uid, webhook_endpoint_id, request_options=request_options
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

    async def ankole_web_webhook_endpoint_controller_index(
        self, *, agent: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> WebhookEndpointListResponse:
        """
        Parameters
        ----------
        agent : typing.Optional[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhookEndpointListResponse
            Webhook endpoints

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.webhooks.ankole_web_webhook_endpoint_controller_index()


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_webhook_endpoint_controller_index(
            agent=agent, request_options=request_options
        )
        return _response.data

    async def ankole_web_webhook_endpoint_controller_delete(
        self, agent_uid: str, webhook_endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WebhookEndpointResponse:
        """
        Parameters
        ----------
        agent_uid : str


        webhook_endpoint_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhookEndpointResponse
            Webhook endpoint

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.webhooks.ankole_web_webhook_endpoint_controller_delete(
                agent_uid="agent_uid",
                webhook_endpoint_id="webhook_endpoint_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.ankole_web_webhook_endpoint_controller_delete(
            agent_uid, webhook_endpoint_id, request_options=request_options
        )
        return _response.data
