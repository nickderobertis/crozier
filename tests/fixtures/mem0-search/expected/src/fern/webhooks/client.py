

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawWebhooksClient, RawWebhooksClient
from .types.create_webhook_request_event_types_item import CreateWebhookRequestEventTypesItem
from .types.create_webhook_response import CreateWebhookResponse
from .types.delete_webhook_response import DeleteWebhookResponse
from .types.get_project_webhooks_response_item import GetProjectWebhooksResponseItem
from .types.update_webhook_request_event_types_item import UpdateWebhookRequestEventTypesItem
from .types.update_webhook_response import UpdateWebhookResponse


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

    def get_project_webhooks(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetProjectWebhooksResponseItem]:
        """
        Retrieve all webhooks for a specific project

        Parameters
        ----------
        project_id : str
            Unique identifier of the project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetProjectWebhooksResponseItem]
            List of webhooks for the project

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.webhooks.get_project_webhooks(
            project_id="project_id",
        )
        """
        _response = self._raw_client.get_project_webhooks(project_id, request_options=request_options)
        return _response.data

    def create_webhook(
        self,
        project_id_path_param: str,
        *,
        url: str,
        name: typing.Optional[str] = OMIT,
        event_types: typing.Optional[typing.Sequence[CreateWebhookRequestEventTypesItem]] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        project_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateWebhookResponse:
        """
        Create a new webhook for a specific project

        Parameters
        ----------
        project_id_path_param : str
            Unique identifier of the project

        url : str
            URL endpoint for the webhook

        name : typing.Optional[str]
            Name of the webhook

        event_types : typing.Optional[typing.Sequence[CreateWebhookRequestEventTypesItem]]
            List of event types to subscribe to

        is_active : typing.Optional[bool]
            Whether the webhook is active

        project_id : typing.Optional[str]
            Unique identifier of the project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateWebhookResponse
            Webhook created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.webhooks.create_webhook(
            project_id_path_param="project_id",
            url="url",
        )
        """
        _response = self._raw_client.create_webhook(
            project_id_path_param,
            url=url,
            name=name,
            event_types=event_types,
            is_active=is_active,
            project_id=project_id,
            request_options=request_options,
        )
        return _response.data

    def update_webhook(
        self,
        webhook_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        event_types: typing.Optional[typing.Sequence[UpdateWebhookRequestEventTypesItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateWebhookResponse:
        """
        Update an existing webhook

        Parameters
        ----------
        webhook_id : str
            Unique identifier of the webhook

        name : typing.Optional[str]
            New name for the webhook

        url : typing.Optional[str]
            New URL endpoint for the webhook

        event_types : typing.Optional[typing.Sequence[UpdateWebhookRequestEventTypesItem]]
            New list of event types to subscribe to

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateWebhookResponse
            Webhook updated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.webhooks.update_webhook(
            webhook_id="webhook_id",
        )
        """
        _response = self._raw_client.update_webhook(
            webhook_id, name=name, url=url, event_types=event_types, request_options=request_options
        )
        return _response.data

    def delete_webhook(
        self, webhook_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteWebhookResponse:
        """
        Delete an existing webhook

        Parameters
        ----------
        webhook_id : str
            Unique identifier of the webhook

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteWebhookResponse
            Webhook deleted successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.webhooks.delete_webhook(
            webhook_id="webhook_id",
        )
        """
        _response = self._raw_client.delete_webhook(webhook_id, request_options=request_options)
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

    async def get_project_webhooks(
        self, project_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetProjectWebhooksResponseItem]:
        """
        Retrieve all webhooks for a specific project

        Parameters
        ----------
        project_id : str
            Unique identifier of the project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetProjectWebhooksResponseItem]
            List of webhooks for the project

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.webhooks.get_project_webhooks(
                project_id="project_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_project_webhooks(project_id, request_options=request_options)
        return _response.data

    async def create_webhook(
        self,
        project_id_path_param: str,
        *,
        url: str,
        name: typing.Optional[str] = OMIT,
        event_types: typing.Optional[typing.Sequence[CreateWebhookRequestEventTypesItem]] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        project_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateWebhookResponse:
        """
        Create a new webhook for a specific project

        Parameters
        ----------
        project_id_path_param : str
            Unique identifier of the project

        url : str
            URL endpoint for the webhook

        name : typing.Optional[str]
            Name of the webhook

        event_types : typing.Optional[typing.Sequence[CreateWebhookRequestEventTypesItem]]
            List of event types to subscribe to

        is_active : typing.Optional[bool]
            Whether the webhook is active

        project_id : typing.Optional[str]
            Unique identifier of the project

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateWebhookResponse
            Webhook created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.webhooks.create_webhook(
                project_id_path_param="project_id",
                url="url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_webhook(
            project_id_path_param,
            url=url,
            name=name,
            event_types=event_types,
            is_active=is_active,
            project_id=project_id,
            request_options=request_options,
        )
        return _response.data

    async def update_webhook(
        self,
        webhook_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        event_types: typing.Optional[typing.Sequence[UpdateWebhookRequestEventTypesItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateWebhookResponse:
        """
        Update an existing webhook

        Parameters
        ----------
        webhook_id : str
            Unique identifier of the webhook

        name : typing.Optional[str]
            New name for the webhook

        url : typing.Optional[str]
            New URL endpoint for the webhook

        event_types : typing.Optional[typing.Sequence[UpdateWebhookRequestEventTypesItem]]
            New list of event types to subscribe to

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateWebhookResponse
            Webhook updated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.webhooks.update_webhook(
                webhook_id="webhook_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_webhook(
            webhook_id, name=name, url=url, event_types=event_types, request_options=request_options
        )
        return _response.data

    async def delete_webhook(
        self, webhook_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteWebhookResponse:
        """
        Delete an existing webhook

        Parameters
        ----------
        webhook_id : str
            Unique identifier of the webhook

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteWebhookResponse
            Webhook deleted successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.webhooks.delete_webhook(
                webhook_id="webhook_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_webhook(webhook_id, request_options=request_options)
        return _response.data
