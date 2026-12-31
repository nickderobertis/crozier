

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.provider_type import ProviderType
from ..types.subscriptions import Subscriptions
from ..types.webhook import Webhook
from .raw_client import AsyncRawWebhooksClient, RawWebhooksClient
from .types.list_webhooks_response import ListWebhooksResponse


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

    def list_webhooks(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListWebhooksResponse:
        """
        List all webhooks for a tailnet.

        OAuth Scope: `webhooks:read`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListWebhooksResponse
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.webhooks.list_webhooks(
            tailnet="example.com",
        )
        """
        _response = self._raw_client.list_webhooks(tailnet, request_options=request_options)
        return _response.data

    def create_webhook(
        self,
        tailnet: str,
        *,
        endpoint_url: str,
        subscriptions: Subscriptions,
        provider_type: typing.Optional[ProviderType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Webhook:
        """
        Create a webhook within a tailnet.

        OAuth Scope: `webhooks`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        endpoint_url : str
            The endpoint that events are sent to from Tailscale via POST requests.

        subscriptions : Subscriptions

        provider_type : typing.Optional[ProviderType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Webhook
            Successful operation.

        Examples
        --------
        from fern import FernApi, SubscriptionsItem

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.webhooks.create_webhook(
            tailnet="example.com",
            endpoint_url="https://example.com/endpoint",
            subscriptions=[
                SubscriptionsItem.NODE_CREATED,
                SubscriptionsItem.USER_DELETED,
            ],
        )
        """
        _response = self._raw_client.create_webhook(
            tailnet,
            endpoint_url=endpoint_url,
            subscriptions=subscriptions,
            provider_type=provider_type,
            request_options=request_options,
        )
        return _response.data

    def get_webhook(self, endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Webhook:
        """
        Retrieve a specific webhook.

        OAuth Scope: `webhooks:read`.

        Parameters
        ----------
        endpoint_id : str
            ID for the webhook endpoint.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Webhook
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.webhooks.get_webhook(
            endpoint_id="endpointId",
        )
        """
        _response = self._raw_client.get_webhook(endpoint_id, request_options=request_options)
        return _response.data

    def delete_webhook(self, endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a specific webhook.

        OAuth Scope: `webhooks`.

        Parameters
        ----------
        endpoint_id : str
            ID for the webhook endpoint.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.webhooks.delete_webhook(
            endpoint_id="endpointId",
        )
        """
        _response = self._raw_client.delete_webhook(endpoint_id, request_options=request_options)
        return _response.data

    def update_webhook(
        self,
        endpoint_id: str,
        *,
        subscriptions: typing.Optional[Subscriptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Webhook:
        """
        Update a specific webhook.

        OAuth Scope: `webhooks`.

        Parameters
        ----------
        endpoint_id : str
            ID for the webhook endpoint.

        subscriptions : typing.Optional[Subscriptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Webhook
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.webhooks.update_webhook(
            endpoint_id="endpointId",
        )
        """
        _response = self._raw_client.update_webhook(
            endpoint_id, subscriptions=subscriptions, request_options=request_options
        )
        return _response.data

    def test_webhook(self, endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Test a specific webhook by sending out a test event to the endpoint URL.
        This endpoint queues the event which is sent out asynchronously.

        If your webhook is configured correctly, within a few seconds your webhook endpoint should receive an event with type of "test".

        OAuth Scope: `webhooks`.

        Parameters
        ----------
        endpoint_id : str
            ID for the webhook endpoint.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.webhooks.test_webhook(
            endpoint_id="endpointId",
        )
        """
        _response = self._raw_client.test_webhook(endpoint_id, request_options=request_options)
        return _response.data

    def rotate_webhook_secret(
        self, endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Webhook:
        """
        Rotate and generate a new secret for a specific webhook.

        This secret is used for generating the `Tailscale-Webhook-Signature` header in requests sent to the endpoint URL.
        Learn more about [verifying webhook event signatures](/kb/1213/webhooks#verifying-an-event-signature).

        OAuth Scope: `webhooks`.

        Parameters
        ----------
        endpoint_id : str
            ID for the webhook endpoint.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Webhook
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.webhooks.rotate_webhook_secret(
            endpoint_id="endpointId",
        )
        """
        _response = self._raw_client.rotate_webhook_secret(endpoint_id, request_options=request_options)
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

    async def list_webhooks(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListWebhooksResponse:
        """
        List all webhooks for a tailnet.

        OAuth Scope: `webhooks:read`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListWebhooksResponse
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.webhooks.list_webhooks(
                tailnet="example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_webhooks(tailnet, request_options=request_options)
        return _response.data

    async def create_webhook(
        self,
        tailnet: str,
        *,
        endpoint_url: str,
        subscriptions: Subscriptions,
        provider_type: typing.Optional[ProviderType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Webhook:
        """
        Create a webhook within a tailnet.

        OAuth Scope: `webhooks`.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        endpoint_url : str
            The endpoint that events are sent to from Tailscale via POST requests.

        subscriptions : Subscriptions

        provider_type : typing.Optional[ProviderType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Webhook
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SubscriptionsItem

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.webhooks.create_webhook(
                tailnet="example.com",
                endpoint_url="https://example.com/endpoint",
                subscriptions=[
                    SubscriptionsItem.NODE_CREATED,
                    SubscriptionsItem.USER_DELETED,
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_webhook(
            tailnet,
            endpoint_url=endpoint_url,
            subscriptions=subscriptions,
            provider_type=provider_type,
            request_options=request_options,
        )
        return _response.data

    async def get_webhook(
        self, endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Webhook:
        """
        Retrieve a specific webhook.

        OAuth Scope: `webhooks:read`.

        Parameters
        ----------
        endpoint_id : str
            ID for the webhook endpoint.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Webhook
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.webhooks.get_webhook(
                endpoint_id="endpointId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_webhook(endpoint_id, request_options=request_options)
        return _response.data

    async def delete_webhook(
        self, endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a specific webhook.

        OAuth Scope: `webhooks`.

        Parameters
        ----------
        endpoint_id : str
            ID for the webhook endpoint.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.webhooks.delete_webhook(
                endpoint_id="endpointId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_webhook(endpoint_id, request_options=request_options)
        return _response.data

    async def update_webhook(
        self,
        endpoint_id: str,
        *,
        subscriptions: typing.Optional[Subscriptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Webhook:
        """
        Update a specific webhook.

        OAuth Scope: `webhooks`.

        Parameters
        ----------
        endpoint_id : str
            ID for the webhook endpoint.

        subscriptions : typing.Optional[Subscriptions]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Webhook
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.webhooks.update_webhook(
                endpoint_id="endpointId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_webhook(
            endpoint_id, subscriptions=subscriptions, request_options=request_options
        )
        return _response.data

    async def test_webhook(self, endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Test a specific webhook by sending out a test event to the endpoint URL.
        This endpoint queues the event which is sent out asynchronously.

        If your webhook is configured correctly, within a few seconds your webhook endpoint should receive an event with type of "test".

        OAuth Scope: `webhooks`.

        Parameters
        ----------
        endpoint_id : str
            ID for the webhook endpoint.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.webhooks.test_webhook(
                endpoint_id="endpointId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.test_webhook(endpoint_id, request_options=request_options)
        return _response.data

    async def rotate_webhook_secret(
        self, endpoint_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Webhook:
        """
        Rotate and generate a new secret for a specific webhook.

        This secret is used for generating the `Tailscale-Webhook-Signature` header in requests sent to the endpoint URL.
        Learn more about [verifying webhook event signatures](/kb/1213/webhooks#verifying-an-event-signature).

        OAuth Scope: `webhooks`.

        Parameters
        ----------
        endpoint_id : str
            ID for the webhook endpoint.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Webhook
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.webhooks.rotate_webhook_secret(
                endpoint_id="endpointId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rotate_webhook_secret(endpoint_id, request_options=request_options)
        return _response.data
