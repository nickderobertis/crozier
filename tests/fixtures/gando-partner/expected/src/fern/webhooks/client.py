

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawWebhooksClient, RawWebhooksClient
from .types.webhooks_create_request_events_item import WebhooksCreateRequestEventsItem
from .types.webhooks_create_response import WebhooksCreateResponse
from .types.webhooks_delete_response import WebhooksDeleteResponse
from .types.webhooks_get_deliveries_response import WebhooksGetDeliveriesResponse
from .types.webhooks_get_secret_response import WebhooksGetSecretResponse
from .types.webhooks_list_response import WebhooksListResponse
from .types.webhooks_rotate_secret_response import WebhooksRotateSecretResponse
from .types.webhooks_test_response import WebhooksTestResponse
from .types.webhooks_update_request_events_item import WebhooksUpdateRequestEventsItem
from .types.webhooks_update_response import WebhooksUpdateResponse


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

    def list(self, *, request_options: typing.Optional[RequestOptions] = None) -> WebhooksListResponse:
        """
        Retrieve all configured webhook endpoints for the authenticated partner (`gando_pk_` key). Each item aggregates subscribed event types.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhooksListResponse
            Successfully retrieved webhook endpoints

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.webhooks.list()
        """
        _response = self._raw_client.list(request_options=request_options)
        return _response.data

    def create(
        self,
        *,
        url: str,
        events: typing.Optional[typing.Sequence[WebhooksCreateRequestEventsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WebhooksCreateResponse:
        """
        Create a webhook URL and signing secret for this partner, and subscribe it to the requested event types. Returns the plain signing secret **exactly once**. Default `events` include all available events (`rental_operator.linked`, `caution.status_changed`, `caution.activated`, `caution.captured`, `caution.expired`, `caution.cancelled`) when omitted.

        Parameters
        ----------
        url : str
            Destination URL (must start with http:// or https://)

        events : typing.Optional[typing.Sequence[WebhooksCreateRequestEventsItem]]
            Event types to subscribe. Defaults to all partner events when omitted.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhooksCreateResponse
            Webhook endpoint created

        Examples
        --------
        from fern.webhooks import WebhooksCreateRequestEventsItem

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.webhooks.create(
            url="https://api.example.com/webhooks/gando",
            events=[
                WebhooksCreateRequestEventsItem.CAUTION_ACTIVATED,
                WebhooksCreateRequestEventsItem.CAUTION_STATUS_CHANGED,
            ],
        )
        """
        _response = self._raw_client.create(url=url, events=events, request_options=request_options)
        return _response.data

    def delete(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> WebhooksDeleteResponse:
        """
        Delete a webhook endpoint and its event subscriptions for the authenticated partner.

        Parameters
        ----------
        id : str
            Partner webhook endpoint id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhooksDeleteResponse
            Webhook endpoint deleted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.webhooks.delete(
            id="id",
        )
        """
        _response = self._raw_client.delete(id, request_options=request_options)
        return _response.data

    def update(
        self,
        id: str,
        *,
        url: typing.Optional[str] = OMIT,
        events: typing.Optional[typing.Sequence[WebhooksUpdateRequestEventsItem]] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WebhooksUpdateResponse:
        """
        Update webhook URL, subscribed event types, or activation status. `{id}` is the partner webhook endpoint id.

        Parameters
        ----------
        id : str
            Partner webhook endpoint id

        url : typing.Optional[str]
            Destination URL (must start with http:// or https://)

        events : typing.Optional[typing.Sequence[WebhooksUpdateRequestEventsItem]]
            Replace the subscribed event list

        is_active : typing.Optional[bool]
            Enable or disable deliveries for this endpoint

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhooksUpdateResponse
            Successfully updated webhook endpoint

        Examples
        --------
        from fern.webhooks import WebhooksUpdateRequestEventsItem

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.webhooks.update(
            id="id",
            events=[
                WebhooksUpdateRequestEventsItem.RENTAL_OPERATOR_LINKED,
                WebhooksUpdateRequestEventsItem.CAUTION_ACTIVATED,
            ],
            is_active=True,
        )
        """
        _response = self._raw_client.update(
            id, url=url, events=events, is_active=is_active, request_options=request_options
        )
        return _response.data

    def rotatesecret(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WebhooksRotateSecretResponse:
        """
        Generate and return a new signing secret for a partner webhook endpoint.

        Parameters
        ----------
        id : str
            Partner webhook endpoint id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhooksRotateSecretResponse
            New secret returned

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.webhooks.rotatesecret(
            id="id",
        )
        """
        _response = self._raw_client.rotatesecret(id, request_options=request_options)
        return _response.data

    def getsecret(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WebhooksGetSecretResponse:
        """
        Decrypt and return the current signing secret for a partner webhook endpoint.

        Parameters
        ----------
        id : str
            Partner webhook endpoint id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhooksGetSecretResponse
            Current secret returned

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.webhooks.getsecret(
            id="id",
        )
        """
        _response = self._raw_client.getsecret(id, request_options=request_options)
        return _response.data

    def test(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> WebhooksTestResponse:
        """
        Sends a sample **`caution.activated`** payload to the endpoint URL. The endpoint must be subscribed to either `caution.activated` or the wildcard `caution.status_changed`.

        Outbound payload schema reference: `#/components/schemas/WebhookCautionStatusChangedEvent` (see Models). The `data.rental_contract` field carries the partner-side contract id set by the rental operator.

        Sample payload sent by this test and the production dispatcher:

        ```json
        {
          "event": "caution.activated",
          "created_at": "2026-03-02T10:00:00.000Z",
          "data": {
            "id": "test_deposit_id",
            "reference": "GAN-TEST",
            "rental_contract": "CTR-TEST-2026",
            "status": "active",
            "previous_status": "pending",
            "amount_cents": 150000,
            "contract_start_at": null,
            "contract_end_at": null,
            "client": null,
            "partner_context": {
              "partner_id": "ptr_xxx",
              "partner_name": "Fleetee",
              "external_id": "fleet_operator_42"
            }
          }
        }
        ```

        Parameters
        ----------
        id : str
            Partner webhook endpoint id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhooksTestResponse
            Test delivery succeeded

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.webhooks.test(
            id="id",
        )
        """
        _response = self._raw_client.test(id, request_options=request_options)
        return _response.data

    def getdeliveries(
        self,
        id: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WebhooksGetDeliveriesResponse:
        """
        Paginated delivery history for a partner webhook endpoint.

        Parameters
        ----------
        id : str
            Partner webhook endpoint id

        limit : typing.Optional[int]
            Page size (1–100, default 20)

        offset : typing.Optional[int]
            Number of deliveries to skip

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhooksGetDeliveriesResponse
            Delivery history

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.webhooks.getdeliveries(
            id="id",
        )
        """
        _response = self._raw_client.getdeliveries(id, limit=limit, offset=offset, request_options=request_options)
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

    async def list(self, *, request_options: typing.Optional[RequestOptions] = None) -> WebhooksListResponse:
        """
        Retrieve all configured webhook endpoints for the authenticated partner (`gando_pk_` key). Each item aggregates subscribed event types.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhooksListResponse
            Successfully retrieved webhook endpoints

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.webhooks.list()


        asyncio.run(main())
        """
        _response = await self._raw_client.list(request_options=request_options)
        return _response.data

    async def create(
        self,
        *,
        url: str,
        events: typing.Optional[typing.Sequence[WebhooksCreateRequestEventsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WebhooksCreateResponse:
        """
        Create a webhook URL and signing secret for this partner, and subscribe it to the requested event types. Returns the plain signing secret **exactly once**. Default `events` include all available events (`rental_operator.linked`, `caution.status_changed`, `caution.activated`, `caution.captured`, `caution.expired`, `caution.cancelled`) when omitted.

        Parameters
        ----------
        url : str
            Destination URL (must start with http:// or https://)

        events : typing.Optional[typing.Sequence[WebhooksCreateRequestEventsItem]]
            Event types to subscribe. Defaults to all partner events when omitted.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhooksCreateResponse
            Webhook endpoint created

        Examples
        --------
        import asyncio

        from fern.webhooks import WebhooksCreateRequestEventsItem

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.webhooks.create(
                url="https://api.example.com/webhooks/gando",
                events=[
                    WebhooksCreateRequestEventsItem.CAUTION_ACTIVATED,
                    WebhooksCreateRequestEventsItem.CAUTION_STATUS_CHANGED,
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create(url=url, events=events, request_options=request_options)
        return _response.data

    async def delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WebhooksDeleteResponse:
        """
        Delete a webhook endpoint and its event subscriptions for the authenticated partner.

        Parameters
        ----------
        id : str
            Partner webhook endpoint id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhooksDeleteResponse
            Webhook endpoint deleted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.webhooks.delete(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete(id, request_options=request_options)
        return _response.data

    async def update(
        self,
        id: str,
        *,
        url: typing.Optional[str] = OMIT,
        events: typing.Optional[typing.Sequence[WebhooksUpdateRequestEventsItem]] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WebhooksUpdateResponse:
        """
        Update webhook URL, subscribed event types, or activation status. `{id}` is the partner webhook endpoint id.

        Parameters
        ----------
        id : str
            Partner webhook endpoint id

        url : typing.Optional[str]
            Destination URL (must start with http:// or https://)

        events : typing.Optional[typing.Sequence[WebhooksUpdateRequestEventsItem]]
            Replace the subscribed event list

        is_active : typing.Optional[bool]
            Enable or disable deliveries for this endpoint

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhooksUpdateResponse
            Successfully updated webhook endpoint

        Examples
        --------
        import asyncio

        from fern.webhooks import WebhooksUpdateRequestEventsItem

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.webhooks.update(
                id="id",
                events=[
                    WebhooksUpdateRequestEventsItem.RENTAL_OPERATOR_LINKED,
                    WebhooksUpdateRequestEventsItem.CAUTION_ACTIVATED,
                ],
                is_active=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update(
            id, url=url, events=events, is_active=is_active, request_options=request_options
        )
        return _response.data

    async def rotatesecret(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WebhooksRotateSecretResponse:
        """
        Generate and return a new signing secret for a partner webhook endpoint.

        Parameters
        ----------
        id : str
            Partner webhook endpoint id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhooksRotateSecretResponse
            New secret returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.webhooks.rotatesecret(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rotatesecret(id, request_options=request_options)
        return _response.data

    async def getsecret(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WebhooksGetSecretResponse:
        """
        Decrypt and return the current signing secret for a partner webhook endpoint.

        Parameters
        ----------
        id : str
            Partner webhook endpoint id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhooksGetSecretResponse
            Current secret returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.webhooks.getsecret(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getsecret(id, request_options=request_options)
        return _response.data

    async def test(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> WebhooksTestResponse:
        """
        Sends a sample **`caution.activated`** payload to the endpoint URL. The endpoint must be subscribed to either `caution.activated` or the wildcard `caution.status_changed`.

        Outbound payload schema reference: `#/components/schemas/WebhookCautionStatusChangedEvent` (see Models). The `data.rental_contract` field carries the partner-side contract id set by the rental operator.

        Sample payload sent by this test and the production dispatcher:

        ```json
        {
          "event": "caution.activated",
          "created_at": "2026-03-02T10:00:00.000Z",
          "data": {
            "id": "test_deposit_id",
            "reference": "GAN-TEST",
            "rental_contract": "CTR-TEST-2026",
            "status": "active",
            "previous_status": "pending",
            "amount_cents": 150000,
            "contract_start_at": null,
            "contract_end_at": null,
            "client": null,
            "partner_context": {
              "partner_id": "ptr_xxx",
              "partner_name": "Fleetee",
              "external_id": "fleet_operator_42"
            }
          }
        }
        ```

        Parameters
        ----------
        id : str
            Partner webhook endpoint id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhooksTestResponse
            Test delivery succeeded

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.webhooks.test(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.test(id, request_options=request_options)
        return _response.data

    async def getdeliveries(
        self,
        id: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WebhooksGetDeliveriesResponse:
        """
        Paginated delivery history for a partner webhook endpoint.

        Parameters
        ----------
        id : str
            Partner webhook endpoint id

        limit : typing.Optional[int]
            Page size (1–100, default 20)

        offset : typing.Optional[int]
            Number of deliveries to skip

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhooksGetDeliveriesResponse
            Delivery history

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.webhooks.getdeliveries(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getdeliveries(
            id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data
