

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawWebhooksClient, RawWebhooksClient
from .types.create_webhook_response import CreateWebhookResponse
from .types.get_webhook_response import GetWebhookResponse
from .types.get_webhooks_response import GetWebhooksResponse
from .types.update_webhook_response import UpdateWebhookResponse
from .types.update_webhooks_request_data import UpdateWebhooksRequestData
from .types.update_webhooks_response import UpdateWebhooksResponse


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

    def get_webhooks(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetWebhooksResponse:
        """
        Get all webhooks.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetWebhooksResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.webhooks.get_webhooks()
        """
        _response = self._raw_client.get_webhooks(request_options=request_options)
        return _response.data

    def create_webhook(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        name: typing.Optional[str] = OMIT,
        method: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        status: typing.Optional[str] = OMIT,
        data: typing.Optional[bool] = OMIT,
        actions: typing.Optional[typing.Any] = OMIT,
        system_collections: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateWebhookResponse:
        """
        Create a new webhook.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        name : typing.Optional[str]
            The name of the webhook.

        method : typing.Optional[str]
            Method used in the webhook.

        url : typing.Optional[str]
            The url of the webhook.

        status : typing.Optional[str]
            The status of the webhook.

        data : typing.Optional[bool]
            If yes, send the content of what was done

        actions : typing.Optional[typing.Any]
            The actions that triggers this webhook.

        system_collections : typing.Optional[typing.Any]
            The collections that triggers this webhook.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateWebhookResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.webhooks.create_webhook()
        """
        _response = self._raw_client.create_webhook(
            fields=fields,
            meta=meta,
            name=name,
            method=method,
            url=url,
            status=status,
            data=data,
            actions=actions,
            system_collections=system_collections,
            request_options=request_options,
        )
        return _response.data

    def delete_webhooks(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete multiple existing webhooks.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.webhooks.delete_webhooks()
        """
        _response = self._raw_client.delete_webhooks(request_options=request_options)
        return _response.data

    def update_webhooks(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        data: typing.Optional[UpdateWebhooksRequestData] = OMIT,
        keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateWebhooksResponse:
        """
        Update multiple webhooks at the same time.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        data : typing.Optional[UpdateWebhooksRequestData]

        keys : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateWebhooksResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.webhooks.update_webhooks()
        """
        _response = self._raw_client.update_webhooks(
            fields=fields,
            limit=limit,
            meta=meta,
            offset=offset,
            sort=sort,
            filter=filter,
            search=search,
            data=data,
            keys=keys,
            request_options=request_options,
        )
        return _response.data

    def get_webhook(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> GetWebhookResponse:
        """
        Retrieve a single webhook by unique identifier.

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetWebhookResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.webhooks.get_webhook(
            id="8cbb43fe-4cdf-4991-8352-c461779cec02",
        )
        """
        _response = self._raw_client.get_webhook(id, request_options=request_options)
        return _response.data

    def delete_webhook(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing webhook

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.webhooks.delete_webhook(
            id="8cbb43fe-4cdf-4991-8352-c461779cec02",
        )
        """
        _response = self._raw_client.delete_webhook(id, request_options=request_options)
        return _response.data

    def update_webhook(
        self,
        id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        name: typing.Optional[str] = OMIT,
        method: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        status: typing.Optional[str] = OMIT,
        data: typing.Optional[bool] = OMIT,
        actions: typing.Optional[typing.Any] = OMIT,
        system_collections: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateWebhookResponse:
        """
        Update an existing webhook

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        name : typing.Optional[str]
            The name of the webhook.

        method : typing.Optional[str]
            Method used in the webhook.

        url : typing.Optional[str]
            The url of the webhook.

        status : typing.Optional[str]
            The status of the webhook.

        data : typing.Optional[bool]
            If yes, send the content of what was done

        actions : typing.Optional[typing.Any]
            The actions that triggers this webhook.

        system_collections : typing.Optional[typing.Any]
            The collections that triggers this webhook.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateWebhookResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.webhooks.update_webhook(
            id="8cbb43fe-4cdf-4991-8352-c461779cec02",
        )
        """
        _response = self._raw_client.update_webhook(
            id,
            fields=fields,
            meta=meta,
            name=name,
            method=method,
            url=url,
            status=status,
            data=data,
            actions=actions,
            system_collections=system_collections,
            request_options=request_options,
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

    async def get_webhooks(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetWebhooksResponse:
        """
        Get all webhooks.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetWebhooksResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.webhooks.get_webhooks()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_webhooks(request_options=request_options)
        return _response.data

    async def create_webhook(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        name: typing.Optional[str] = OMIT,
        method: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        status: typing.Optional[str] = OMIT,
        data: typing.Optional[bool] = OMIT,
        actions: typing.Optional[typing.Any] = OMIT,
        system_collections: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateWebhookResponse:
        """
        Create a new webhook.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        name : typing.Optional[str]
            The name of the webhook.

        method : typing.Optional[str]
            Method used in the webhook.

        url : typing.Optional[str]
            The url of the webhook.

        status : typing.Optional[str]
            The status of the webhook.

        data : typing.Optional[bool]
            If yes, send the content of what was done

        actions : typing.Optional[typing.Any]
            The actions that triggers this webhook.

        system_collections : typing.Optional[typing.Any]
            The collections that triggers this webhook.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateWebhookResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.webhooks.create_webhook()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_webhook(
            fields=fields,
            meta=meta,
            name=name,
            method=method,
            url=url,
            status=status,
            data=data,
            actions=actions,
            system_collections=system_collections,
            request_options=request_options,
        )
        return _response.data

    async def delete_webhooks(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete multiple existing webhooks.

        Parameters
        ----------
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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.webhooks.delete_webhooks()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_webhooks(request_options=request_options)
        return _response.data

    async def update_webhooks(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        data: typing.Optional[UpdateWebhooksRequestData] = OMIT,
        keys: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateWebhooksResponse:
        """
        Update multiple webhooks at the same time.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        data : typing.Optional[UpdateWebhooksRequestData]

        keys : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateWebhooksResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.webhooks.update_webhooks()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_webhooks(
            fields=fields,
            limit=limit,
            meta=meta,
            offset=offset,
            sort=sort,
            filter=filter,
            search=search,
            data=data,
            keys=keys,
            request_options=request_options,
        )
        return _response.data

    async def get_webhook(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetWebhookResponse:
        """
        Retrieve a single webhook by unique identifier.

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetWebhookResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.webhooks.get_webhook(
                id="8cbb43fe-4cdf-4991-8352-c461779cec02",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_webhook(id, request_options=request_options)
        return _response.data

    async def delete_webhook(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing webhook

        Parameters
        ----------
        id : str
            Unique identifier for the object.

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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.webhooks.delete_webhook(
                id="8cbb43fe-4cdf-4991-8352-c461779cec02",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_webhook(id, request_options=request_options)
        return _response.data

    async def update_webhook(
        self,
        id: str,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        name: typing.Optional[str] = OMIT,
        method: typing.Optional[str] = OMIT,
        url: typing.Optional[str] = OMIT,
        status: typing.Optional[str] = OMIT,
        data: typing.Optional[bool] = OMIT,
        actions: typing.Optional[typing.Any] = OMIT,
        system_collections: typing.Optional[typing.Any] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateWebhookResponse:
        """
        Update an existing webhook

        Parameters
        ----------
        id : str
            Unique identifier for the object.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        name : typing.Optional[str]
            The name of the webhook.

        method : typing.Optional[str]
            Method used in the webhook.

        url : typing.Optional[str]
            The url of the webhook.

        status : typing.Optional[str]
            The status of the webhook.

        data : typing.Optional[bool]
            If yes, send the content of what was done

        actions : typing.Optional[typing.Any]
            The actions that triggers this webhook.

        system_collections : typing.Optional[typing.Any]
            The collections that triggers this webhook.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateWebhookResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.webhooks.update_webhook(
                id="8cbb43fe-4cdf-4991-8352-c461779cec02",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_webhook(
            id,
            fields=fields,
            meta=meta,
            name=name,
            method=method,
            url=url,
            status=status,
            data=data,
            actions=actions,
            system_collections=system_collections,
            request_options=request_options,
        )
        return _response.data
