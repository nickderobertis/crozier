

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.notification_dto import NotificationDto
from ..types.notification_level import NotificationLevel
from ..types.notification_type import NotificationType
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

    def get_notifications(
        self,
        *,
        id: typing.Optional[str] = None,
        level: typing.Optional[NotificationLevel] = None,
        type: typing.Optional[NotificationType] = None,
        unread: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[NotificationDto]:
        """
        Retrieve a list of notifications.

        Parameters
        ----------
        id : typing.Optional[str]
            Filter by notification ID

        level : typing.Optional[NotificationLevel]

        type : typing.Optional[NotificationType]

        unread : typing.Optional[bool]
            Filter by unread status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[NotificationDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.notifications.get_notifications()
        """
        _response = self._raw_client.get_notifications(
            id=id, level=level, type=type, unread=unread, request_options=request_options
        )
        return _response.data

    def update_notifications(
        self,
        *,
        ids: typing.Sequence[str],
        read_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update a list of notifications. Allows to bulk-set the read status of notifications.

        Parameters
        ----------
        ids : typing.Sequence[str]
            Notification IDs to update

        read_at : typing.Optional[dt.datetime]
            Date when notifications were read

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
            token="YOUR_TOKEN",
        )
        client.notifications.update_notifications(
            ids=["ids"],
        )
        """
        _response = self._raw_client.update_notifications(ids=ids, read_at=read_at, request_options=request_options)
        return _response.data

    def delete_notifications(
        self, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a list of notifications at once.

        Parameters
        ----------
        ids : typing.Sequence[str]
            Notification IDs to delete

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
            token="YOUR_TOKEN",
        )
        client.notifications.delete_notifications(
            ids=["ids"],
        )
        """
        _response = self._raw_client.delete_notifications(ids=ids, request_options=request_options)
        return _response.data

    def get_notification(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> NotificationDto:
        """
        Retrieve a specific notification identified by id.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NotificationDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.notifications.get_notification(
            id="id",
        )
        """
        _response = self._raw_client.get_notification(id, request_options=request_options)
        return _response.data

    def update_notification(
        self,
        id: str,
        *,
        read_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NotificationDto:
        """
        Update a specific notification to set its read status.

        Parameters
        ----------
        id : str

        read_at : typing.Optional[dt.datetime]
            Date when notification was read

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NotificationDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.notifications.update_notification(
            id="id",
        )
        """
        _response = self._raw_client.update_notification(id, read_at=read_at, request_options=request_options)
        return _response.data

    def delete_notification(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a specific notification.

        Parameters
        ----------
        id : str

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
            token="YOUR_TOKEN",
        )
        client.notifications.delete_notification(
            id="id",
        )
        """
        _response = self._raw_client.delete_notification(id, request_options=request_options)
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

    async def get_notifications(
        self,
        *,
        id: typing.Optional[str] = None,
        level: typing.Optional[NotificationLevel] = None,
        type: typing.Optional[NotificationType] = None,
        unread: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[NotificationDto]:
        """
        Retrieve a list of notifications.

        Parameters
        ----------
        id : typing.Optional[str]
            Filter by notification ID

        level : typing.Optional[NotificationLevel]

        type : typing.Optional[NotificationType]

        unread : typing.Optional[bool]
            Filter by unread status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[NotificationDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.notifications.get_notifications()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_notifications(
            id=id, level=level, type=type, unread=unread, request_options=request_options
        )
        return _response.data

    async def update_notifications(
        self,
        *,
        ids: typing.Sequence[str],
        read_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update a list of notifications. Allows to bulk-set the read status of notifications.

        Parameters
        ----------
        ids : typing.Sequence[str]
            Notification IDs to update

        read_at : typing.Optional[dt.datetime]
            Date when notifications were read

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.notifications.update_notifications(
                ids=["ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_notifications(
            ids=ids, read_at=read_at, request_options=request_options
        )
        return _response.data

    async def delete_notifications(
        self, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a list of notifications at once.

        Parameters
        ----------
        ids : typing.Sequence[str]
            Notification IDs to delete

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.notifications.delete_notifications(
                ids=["ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_notifications(ids=ids, request_options=request_options)
        return _response.data

    async def get_notification(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NotificationDto:
        """
        Retrieve a specific notification identified by id.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NotificationDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.notifications.get_notification(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_notification(id, request_options=request_options)
        return _response.data

    async def update_notification(
        self,
        id: str,
        *,
        read_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NotificationDto:
        """
        Update a specific notification to set its read status.

        Parameters
        ----------
        id : str

        read_at : typing.Optional[dt.datetime]
            Date when notification was read

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NotificationDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.notifications.update_notification(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_notification(id, read_at=read_at, request_options=request_options)
        return _response.data

    async def delete_notification(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a specific notification.

        Parameters
        ----------
        id : str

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.notifications.delete_notification(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_notification(id, request_options=request_options)
        return _response.data
