

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.google_protobuf_empty import GoogleProtobufEmpty
from ..types.notification_v1list_notifications_response import NotificationV1ListNotificationsResponse
from .raw_client import AsyncRawNotificationserviceClient, RawNotificationserviceClient


class NotificationserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawNotificationserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawNotificationserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawNotificationserviceClient
        """
        return self._raw_client

    def listnotifications(
        self,
        *,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        order_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NotificationV1ListNotificationsResponse:
        """
        Lists notifications for the authenticated user with pagination.

         Default page size is 15, maximum is 15.
         Supports order_by: "created_at" or "state" with optional " asc"/" desc" suffix.

         Errors:
           - NOT_FOUND (404): no notifications found for user
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        page_size : typing.Optional[int]
            The maximum number of notifications to return. The service may return fewer
             than this value. If unspecified, at most 15 notifications will be returned.
             The maximum value is 15; values above 15 will be coerced to 15.

        page_token : typing.Optional[str]
            A token identifying a page of results the server should return.

        order_by : typing.Optional[str]
            The field to sort by, followed by direction (e.g., "created_at desc" or "state asc").
             Supported fields: "created_at", "state". If unspecified, defaults to "created_at desc".

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NotificationV1ListNotificationsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.notificationservice.listnotifications()
        """
        _response = self._raw_client.listnotifications(
            page_size=page_size, page_token=page_token, order_by=order_by, request_options=request_options
        )
        return _response.data

    def markasread(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> GoogleProtobufEmpty:
        """
        Mark a notification as read.

         Errors:
           - INVALID_ARGUMENT (400): invalid notification ID format
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str
            The identifier of the notification to mark as read.
             Required.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GoogleProtobufEmpty
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.notificationservice.markasread(
            id="id",
        )
        """
        _response = self._raw_client.markasread(id, request_options=request_options)
        return _response.data


class AsyncNotificationserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawNotificationserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawNotificationserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawNotificationserviceClient
        """
        return self._raw_client

    async def listnotifications(
        self,
        *,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        order_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NotificationV1ListNotificationsResponse:
        """
        Lists notifications for the authenticated user with pagination.

         Default page size is 15, maximum is 15.
         Supports order_by: "created_at" or "state" with optional " asc"/" desc" suffix.

         Errors:
           - NOT_FOUND (404): no notifications found for user
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        page_size : typing.Optional[int]
            The maximum number of notifications to return. The service may return fewer
             than this value. If unspecified, at most 15 notifications will be returned.
             The maximum value is 15; values above 15 will be coerced to 15.

        page_token : typing.Optional[str]
            A token identifying a page of results the server should return.

        order_by : typing.Optional[str]
            The field to sort by, followed by direction (e.g., "created_at desc" or "state asc").
             Supported fields: "created_at", "state". If unspecified, defaults to "created_at desc".

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NotificationV1ListNotificationsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.notificationservice.listnotifications()


        asyncio.run(main())
        """
        _response = await self._raw_client.listnotifications(
            page_size=page_size, page_token=page_token, order_by=order_by, request_options=request_options
        )
        return _response.data

    async def markasread(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GoogleProtobufEmpty:
        """
        Mark a notification as read.

         Errors:
           - INVALID_ARGUMENT (400): invalid notification ID format
           - UNAUTHENTICATED (401): missing or invalid auth token
           - INTERNAL (500): database failure

        Parameters
        ----------
        id : str
            The identifier of the notification to mark as read.
             Required.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GoogleProtobufEmpty
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.notificationservice.markasread(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.markasread(id, request_options=request_options)
        return _response.data
