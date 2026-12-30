

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.item_list_webhook_resource import ItemListWebhookResource
from ..types.resource_id import ResourceId
from ..types.webhook import Webhook
from ..types.webhook_page import WebhookPage
from ..types.webhook_resource import WebhookResource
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

    def find_webhooks(
        self,
        *,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        name: typing.Optional[str] = None,
        resource: typing.Optional[str] = None,
        event: typing.Optional[str] = None,
        callback: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WebhookPage:
        """
        Searches all webhooks available for a current user. Searches by name, resource, event, callback URL, or whether they are enabled. Returns a paged list of Webhooks

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        name : typing.Optional[str]
            A name of a webhook

        resource : typing.Optional[str]
            A name of a resource, available values: 'CccCampaign', 'CallBroadcast', 'TextBroadcast',  'OutboundCall', 'OutboundText', 'InboundCall', 'InboundText', 'ContactList'

        event : typing.Optional[str]
            A name of event, available values: 'started', 'stopped', 'finished'

        callback : typing.Optional[str]
            A callback URL

        enabled : typing.Optional[bool]
            Specifies whether webhook is enabled

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhookPage
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.webhooks.find_webhooks()
        """
        _response = self._raw_client.find_webhooks(
            fields=fields,
            limit=limit,
            offset=offset,
            name=name,
            resource=resource,
            event=event,
            callback=callback,
            enabled=enabled,
            request_options=request_options,
        )
        return _response.data

    def create_webhook(
        self,
        *,
        callback: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        events: typing.Optional[typing.Sequence[str]] = OMIT,
        expires_at: typing.Optional[int] = OMIT,
        fields: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        non_strict_ssl: typing.Optional[bool] = OMIT,
        resource: typing.Optional[str] = OMIT,
        secret: typing.Optional[str] = OMIT,
        single_use: typing.Optional[bool] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResourceId:
        """
        Create a Webhook for notification in the CallFire system. Use the webhooks API to receive notifications of important CallFire events. Select the resource to listen to, and then choose the resource events to receive notifications on. When an event triggers, a POST will be made to the callback URL with a payload of notification information. Available resources and their events include 'CccCampaign': ['started', 'stopped', 'finished'], 'CallBroadcast': ['started', 'stopped', 'finished'], 'TextBroadcast': ['started', 'stopped', 'finished'], 'OutboundCall': ['finished'], 'InboundCall': ['finished'], 'OutboundText': ['finished'], 'InboundText': ['finished'], 'ContactList': ['validationFinished', 'validationFailed'], 'MonthlyRenewal': ['failed', 'finished'], 'LowBalance': ['failed', 'finished']. Webhooks support secret token which is used as signing key to HmacSHA1 hash of json payload which is returned in 'X-CallFire-Signature' header. This header can be used to verify callback POST is coming from CallFire. See [security guide](https://developers.callfire.com/security-guide.html)

        Parameters
        ----------
        callback : typing.Optional[str]
            URL that webhook will send POST to on resource event trigger

        created_at : typing.Optional[int]
            A time when the given resource was created, formatted in unix time milliseconds (read only). Example: 1473781817000

        enabled : typing.Optional[bool]
            A parameter which allows the webhook to send requests to unknown ssl endpoints (ssl certificate verification is disabled)

        events : typing.Optional[typing.Sequence[str]]
            Comma separated list of events on resource that will trigger callbacks (ex: STARTED, STOPPED, FINISHED, etc...).

        expires_at : typing.Optional[int]
            ~

        fields : typing.Optional[str]
            A limit callback response to a particular fields

        id : typing.Optional[int]
            An id of a webhook

        name : typing.Optional[str]
            A name of a webhook

        non_strict_ssl : typing.Optional[bool]
            A parameter which allows the webhook to send requests to unknown ssl endpoints (ssl certificate verification is disabled)

        resource : typing.Optional[str]
            A resource name that webhook is watching events on. Use GET /webhooks/resources to determine resources and events available (ex: InboundCall, OutboundCall, InboundText, OutboundText, CallBroadcast, TextBroadcast, etc...)

        secret : typing.Optional[str]
            Webhook secret token which is used as a signing key to HmacSHA1 hash of json payload which is returned in 'X-CallFire-Signature' header. This header can be used to verify callback POST is coming from CallFire. See [security guide](https://developers.callfire.com/security-guide.html)

        single_use : typing.Optional[bool]
            If true is set then webhook triggers only once. Afterwards the webhook will be deleted

        updated_at : typing.Optional[int]
            A time when the given resource was updated, formatted in unix time milliseconds (read only). Example: 1473781817000

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResourceId
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.webhooks.create_webhook()
        """
        _response = self._raw_client.create_webhook(
            callback=callback,
            created_at=created_at,
            enabled=enabled,
            events=events,
            expires_at=expires_at,
            fields=fields,
            id=id,
            name=name,
            non_strict_ssl=non_strict_ssl,
            resource=resource,
            secret=secret,
            single_use=single_use,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    def find_webhook_resources(
        self, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ItemListWebhookResource:
        """
        Searches for webhook resources. Available resources include 'CccCampaign': ['started', 'stopped', 'finished'], 'CallBroadcast': ['started', 'stopped', 'finished'], 'TextBroadcast': ['started', 'stopped', 'finished'], 'OutboundCall': ['finished'], 'InboundCall': ['finished'], 'OutboundText': ['finished'], 'InboundText': ['finished'], 'ContactList': ['validationFinished', 'validationFailed'], 'MonthlyRenewal': ['failed', 'finished'], 'LowBalance': ['failed', 'finished']

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ItemListWebhookResource
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.webhooks.find_webhook_resources()
        """
        _response = self._raw_client.find_webhook_resources(fields=fields, request_options=request_options)
        return _response.data

    def get_webhook_resource(
        self,
        resource: str,
        *,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WebhookResource:
        """
        Returns information about supported events for a given webhook resource

        Parameters
        ----------
        resource : str
            A name of a webhook resource. Available resources include 'CccCampaign': ['started', 'stopped', 'finished'], 'CallBroadcast': ['started', 'stopped', 'finished'], 'TextBroadcast': ['started', 'stopped', 'finished'], 'OutboundCall': ['finished'], 'InboundCall': ['finished'], 'OutboundText': ['finished'], 'InboundText': ['finished'], 'ContactList': ['validationFinished', 'validationFailed'], 'MonthlyRenewal': ['failed', 'finished'], 'LowBalance': ['failed', 'finished']

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhookResource
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.webhooks.get_webhook_resource(
            resource="resource",
        )
        """
        _response = self._raw_client.get_webhook_resource(resource, fields=fields, request_options=request_options)
        return _response.data

    def get_webhook(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> Webhook:
        """
        Returns a single Webhook instance for a given webhook id

        Parameters
        ----------
        id : int
            An id of a webhook

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Webhook
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.webhooks.get_webhook(
            id=1000000,
        )
        """
        _response = self._raw_client.get_webhook(id, fields=fields, request_options=request_options)
        return _response.data

    def update_webhook(
        self,
        id_: int,
        *,
        callback: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        events: typing.Optional[typing.Sequence[str]] = OMIT,
        expires_at: typing.Optional[int] = OMIT,
        fields: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        non_strict_ssl: typing.Optional[bool] = OMIT,
        resource: typing.Optional[str] = OMIT,
        secret: typing.Optional[str] = OMIT,
        single_use: typing.Optional[bool] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates the information in existing webhook

        Parameters
        ----------
        id_ : int
            An id of a webhook

        callback : typing.Optional[str]
            URL that webhook will send POST to on resource event trigger

        created_at : typing.Optional[int]
            A time when the given resource was created, formatted in unix time milliseconds (read only). Example: 1473781817000

        enabled : typing.Optional[bool]
            A parameter which allows the webhook to send requests to unknown ssl endpoints (ssl certificate verification is disabled)

        events : typing.Optional[typing.Sequence[str]]
            Comma separated list of events on resource that will trigger callbacks (ex: STARTED, STOPPED, FINISHED, etc...).

        expires_at : typing.Optional[int]
            ~

        fields : typing.Optional[str]
            A limit callback response to a particular fields

        id : typing.Optional[int]
            An id of a webhook

        name : typing.Optional[str]
            A name of a webhook

        non_strict_ssl : typing.Optional[bool]
            A parameter which allows the webhook to send requests to unknown ssl endpoints (ssl certificate verification is disabled)

        resource : typing.Optional[str]
            A resource name that webhook is watching events on. Use GET /webhooks/resources to determine resources and events available (ex: InboundCall, OutboundCall, InboundText, OutboundText, CallBroadcast, TextBroadcast, etc...)

        secret : typing.Optional[str]
            Webhook secret token which is used as a signing key to HmacSHA1 hash of json payload which is returned in 'X-CallFire-Signature' header. This header can be used to verify callback POST is coming from CallFire. See [security guide](https://developers.callfire.com/security-guide.html)

        single_use : typing.Optional[bool]
            If true is set then webhook triggers only once. Afterwards the webhook will be deleted

        updated_at : typing.Optional[int]
            A time when the given resource was updated, formatted in unix time milliseconds (read only). Example: 1473781817000

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.webhooks.update_webhook(
            id_=1000000,
        )
        """
        _response = self._raw_client.update_webhook(
            id_,
            callback=callback,
            created_at=created_at,
            enabled=enabled,
            events=events,
            expires_at=expires_at,
            fields=fields,
            id=id,
            name=name,
            non_strict_ssl=non_strict_ssl,
            resource=resource,
            secret=secret,
            single_use=single_use,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    def delete_webhook(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes a webhook instance. Will be removed permanently

        Parameters
        ----------
        id : int
            An Id of a webhook

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.webhooks.delete_webhook(
            id=1000000,
        )
        """
        _response = self._raw_client.delete_webhook(id, request_options=request_options)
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

    async def find_webhooks(
        self,
        *,
        fields: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        name: typing.Optional[str] = None,
        resource: typing.Optional[str] = None,
        event: typing.Optional[str] = None,
        callback: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WebhookPage:
        """
        Searches all webhooks available for a current user. Searches by name, resource, event, callback URL, or whether they are enabled. Returns a paged list of Webhooks

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        name : typing.Optional[str]
            A name of a webhook

        resource : typing.Optional[str]
            A name of a resource, available values: 'CccCampaign', 'CallBroadcast', 'TextBroadcast',  'OutboundCall', 'OutboundText', 'InboundCall', 'InboundText', 'ContactList'

        event : typing.Optional[str]
            A name of event, available values: 'started', 'stopped', 'finished'

        callback : typing.Optional[str]
            A callback URL

        enabled : typing.Optional[bool]
            Specifies whether webhook is enabled

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhookPage
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.webhooks.find_webhooks()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_webhooks(
            fields=fields,
            limit=limit,
            offset=offset,
            name=name,
            resource=resource,
            event=event,
            callback=callback,
            enabled=enabled,
            request_options=request_options,
        )
        return _response.data

    async def create_webhook(
        self,
        *,
        callback: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        events: typing.Optional[typing.Sequence[str]] = OMIT,
        expires_at: typing.Optional[int] = OMIT,
        fields: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        non_strict_ssl: typing.Optional[bool] = OMIT,
        resource: typing.Optional[str] = OMIT,
        secret: typing.Optional[str] = OMIT,
        single_use: typing.Optional[bool] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResourceId:
        """
        Create a Webhook for notification in the CallFire system. Use the webhooks API to receive notifications of important CallFire events. Select the resource to listen to, and then choose the resource events to receive notifications on. When an event triggers, a POST will be made to the callback URL with a payload of notification information. Available resources and their events include 'CccCampaign': ['started', 'stopped', 'finished'], 'CallBroadcast': ['started', 'stopped', 'finished'], 'TextBroadcast': ['started', 'stopped', 'finished'], 'OutboundCall': ['finished'], 'InboundCall': ['finished'], 'OutboundText': ['finished'], 'InboundText': ['finished'], 'ContactList': ['validationFinished', 'validationFailed'], 'MonthlyRenewal': ['failed', 'finished'], 'LowBalance': ['failed', 'finished']. Webhooks support secret token which is used as signing key to HmacSHA1 hash of json payload which is returned in 'X-CallFire-Signature' header. This header can be used to verify callback POST is coming from CallFire. See [security guide](https://developers.callfire.com/security-guide.html)

        Parameters
        ----------
        callback : typing.Optional[str]
            URL that webhook will send POST to on resource event trigger

        created_at : typing.Optional[int]
            A time when the given resource was created, formatted in unix time milliseconds (read only). Example: 1473781817000

        enabled : typing.Optional[bool]
            A parameter which allows the webhook to send requests to unknown ssl endpoints (ssl certificate verification is disabled)

        events : typing.Optional[typing.Sequence[str]]
            Comma separated list of events on resource that will trigger callbacks (ex: STARTED, STOPPED, FINISHED, etc...).

        expires_at : typing.Optional[int]
            ~

        fields : typing.Optional[str]
            A limit callback response to a particular fields

        id : typing.Optional[int]
            An id of a webhook

        name : typing.Optional[str]
            A name of a webhook

        non_strict_ssl : typing.Optional[bool]
            A parameter which allows the webhook to send requests to unknown ssl endpoints (ssl certificate verification is disabled)

        resource : typing.Optional[str]
            A resource name that webhook is watching events on. Use GET /webhooks/resources to determine resources and events available (ex: InboundCall, OutboundCall, InboundText, OutboundText, CallBroadcast, TextBroadcast, etc...)

        secret : typing.Optional[str]
            Webhook secret token which is used as a signing key to HmacSHA1 hash of json payload which is returned in 'X-CallFire-Signature' header. This header can be used to verify callback POST is coming from CallFire. See [security guide](https://developers.callfire.com/security-guide.html)

        single_use : typing.Optional[bool]
            If true is set then webhook triggers only once. Afterwards the webhook will be deleted

        updated_at : typing.Optional[int]
            A time when the given resource was updated, formatted in unix time milliseconds (read only). Example: 1473781817000

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResourceId
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.webhooks.create_webhook()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_webhook(
            callback=callback,
            created_at=created_at,
            enabled=enabled,
            events=events,
            expires_at=expires_at,
            fields=fields,
            id=id,
            name=name,
            non_strict_ssl=non_strict_ssl,
            resource=resource,
            secret=secret,
            single_use=single_use,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    async def find_webhook_resources(
        self, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ItemListWebhookResource:
        """
        Searches for webhook resources. Available resources include 'CccCampaign': ['started', 'stopped', 'finished'], 'CallBroadcast': ['started', 'stopped', 'finished'], 'TextBroadcast': ['started', 'stopped', 'finished'], 'OutboundCall': ['finished'], 'InboundCall': ['finished'], 'OutboundText': ['finished'], 'InboundText': ['finished'], 'ContactList': ['validationFinished', 'validationFailed'], 'MonthlyRenewal': ['failed', 'finished'], 'LowBalance': ['failed', 'finished']

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ItemListWebhookResource
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.webhooks.find_webhook_resources()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_webhook_resources(fields=fields, request_options=request_options)
        return _response.data

    async def get_webhook_resource(
        self,
        resource: str,
        *,
        fields: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WebhookResource:
        """
        Returns information about supported events for a given webhook resource

        Parameters
        ----------
        resource : str
            A name of a webhook resource. Available resources include 'CccCampaign': ['started', 'stopped', 'finished'], 'CallBroadcast': ['started', 'stopped', 'finished'], 'TextBroadcast': ['started', 'stopped', 'finished'], 'OutboundCall': ['finished'], 'InboundCall': ['finished'], 'OutboundText': ['finished'], 'InboundText': ['finished'], 'ContactList': ['validationFinished', 'validationFailed'], 'MonthlyRenewal': ['failed', 'finished'], 'LowBalance': ['failed', 'finished']

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WebhookResource
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.webhooks.get_webhook_resource(
                resource="resource",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_webhook_resource(
            resource, fields=fields, request_options=request_options
        )
        return _response.data

    async def get_webhook(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> Webhook:
        """
        Returns a single Webhook instance for a given webhook id

        Parameters
        ----------
        id : int
            An id of a webhook

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Webhook
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.webhooks.get_webhook(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_webhook(id, fields=fields, request_options=request_options)
        return _response.data

    async def update_webhook(
        self,
        id_: int,
        *,
        callback: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        events: typing.Optional[typing.Sequence[str]] = OMIT,
        expires_at: typing.Optional[int] = OMIT,
        fields: typing.Optional[str] = OMIT,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        non_strict_ssl: typing.Optional[bool] = OMIT,
        resource: typing.Optional[str] = OMIT,
        secret: typing.Optional[str] = OMIT,
        single_use: typing.Optional[bool] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates the information in existing webhook

        Parameters
        ----------
        id_ : int
            An id of a webhook

        callback : typing.Optional[str]
            URL that webhook will send POST to on resource event trigger

        created_at : typing.Optional[int]
            A time when the given resource was created, formatted in unix time milliseconds (read only). Example: 1473781817000

        enabled : typing.Optional[bool]
            A parameter which allows the webhook to send requests to unknown ssl endpoints (ssl certificate verification is disabled)

        events : typing.Optional[typing.Sequence[str]]
            Comma separated list of events on resource that will trigger callbacks (ex: STARTED, STOPPED, FINISHED, etc...).

        expires_at : typing.Optional[int]
            ~

        fields : typing.Optional[str]
            A limit callback response to a particular fields

        id : typing.Optional[int]
            An id of a webhook

        name : typing.Optional[str]
            A name of a webhook

        non_strict_ssl : typing.Optional[bool]
            A parameter which allows the webhook to send requests to unknown ssl endpoints (ssl certificate verification is disabled)

        resource : typing.Optional[str]
            A resource name that webhook is watching events on. Use GET /webhooks/resources to determine resources and events available (ex: InboundCall, OutboundCall, InboundText, OutboundText, CallBroadcast, TextBroadcast, etc...)

        secret : typing.Optional[str]
            Webhook secret token which is used as a signing key to HmacSHA1 hash of json payload which is returned in 'X-CallFire-Signature' header. This header can be used to verify callback POST is coming from CallFire. See [security guide](https://developers.callfire.com/security-guide.html)

        single_use : typing.Optional[bool]
            If true is set then webhook triggers only once. Afterwards the webhook will be deleted

        updated_at : typing.Optional[int]
            A time when the given resource was updated, formatted in unix time milliseconds (read only). Example: 1473781817000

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
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.webhooks.update_webhook(
                id_=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_webhook(
            id_,
            callback=callback,
            created_at=created_at,
            enabled=enabled,
            events=events,
            expires_at=expires_at,
            fields=fields,
            id=id,
            name=name,
            non_strict_ssl=non_strict_ssl,
            resource=resource,
            secret=secret,
            single_use=single_use,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    async def delete_webhook(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes a webhook instance. Will be removed permanently

        Parameters
        ----------
        id : int
            An Id of a webhook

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
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.webhooks.delete_webhook(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_webhook(id, request_options=request_options)
        return _response.data
