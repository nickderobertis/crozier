

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.notification_list_response import NotificationListResponse
from ..types.notification_mark_all_read_response import NotificationMarkAllReadResponse
from ..types.notification_mark_read_response import NotificationMarkReadResponse
from .raw_client import AsyncRawNotificationsClient, RawNotificationsClient


OMIT = typing.cast(typing.Any, ...)


class NotificationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawNotificationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawNotificationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawNotificationsClient
        """
        return self._raw_client

    def list_notifications(
        self,
        *,
        skip: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        unread_only: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NotificationListResponse:
        """
        Retrieve a paginated list of notifications for the authenticated user with optional filtering by read status.

        Parameters
        ----------
        skip : typing.Optional[int]
            Number of items to skip for pagination

        limit : typing.Optional[int]
            Maximum items to return (max: 100)

        unread_only : typing.Optional[bool]
            Filter to unread notifications only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NotificationListResponse
            Successfully retrieved notifications

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.notifications.list_notifications()
        """
        _response = self._raw_client.list_notifications(
            skip=skip, limit=limit, unread_only=unread_only, request_options=request_options
        )
        return _response.data

    def mark_notification_as_read(
        self, notification_id: int, *, is_read: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> NotificationMarkReadResponse:
        """
        Mark a specific notification as read for the authenticated user.

        Parameters
        ----------
        notification_id : int

        is_read : bool
            Mark as read/unread

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NotificationMarkReadResponse
            Successfully marked notification as read

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.notifications.mark_notification_as_read(
            notification_id=1,
            is_read=True,
        )
        """
        _response = self._raw_client.mark_notification_as_read(
            notification_id, is_read=is_read, request_options=request_options
        )
        return _response.data

    def mark_all_notifications_as_read(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NotificationMarkAllReadResponse:
        """
        Mark all notifications as read for the authenticated user in a single operation.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NotificationMarkAllReadResponse
            Successfully marked all notifications as read

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.notifications.mark_all_notifications_as_read()
        """
        _response = self._raw_client.mark_all_notifications_as_read(request_options=request_options)
        return _response.data


class AsyncNotificationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawNotificationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawNotificationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawNotificationsClient
        """
        return self._raw_client

    async def list_notifications(
        self,
        *,
        skip: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        unread_only: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NotificationListResponse:
        """
        Retrieve a paginated list of notifications for the authenticated user with optional filtering by read status.

        Parameters
        ----------
        skip : typing.Optional[int]
            Number of items to skip for pagination

        limit : typing.Optional[int]
            Maximum items to return (max: 100)

        unread_only : typing.Optional[bool]
            Filter to unread notifications only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NotificationListResponse
            Successfully retrieved notifications

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.notifications.list_notifications()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_notifications(
            skip=skip, limit=limit, unread_only=unread_only, request_options=request_options
        )
        return _response.data

    async def mark_notification_as_read(
        self, notification_id: int, *, is_read: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> NotificationMarkReadResponse:
        """
        Mark a specific notification as read for the authenticated user.

        Parameters
        ----------
        notification_id : int

        is_read : bool
            Mark as read/unread

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NotificationMarkReadResponse
            Successfully marked notification as read

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.notifications.mark_notification_as_read(
                notification_id=1,
                is_read=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.mark_notification_as_read(
            notification_id, is_read=is_read, request_options=request_options
        )
        return _response.data

    async def mark_all_notifications_as_read(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NotificationMarkAllReadResponse:
        """
        Mark all notifications as read for the authenticated user in a single operation.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NotificationMarkAllReadResponse
            Successfully marked all notifications as read

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.notifications.mark_all_notifications_as_read()


        asyncio.run(main())
        """
        _response = await self._raw_client.mark_all_notifications_as_read(request_options=request_options)
        return _response.data
