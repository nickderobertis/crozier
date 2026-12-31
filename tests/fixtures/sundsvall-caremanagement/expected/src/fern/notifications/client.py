

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.notification import Notification
from ..types.notification_sub_type import NotificationSubType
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

    def acknowledge_all(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Sets `acknowledged=true` on every unacknowledged notification belonging to the errand.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.notifications.acknowledge_all(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.acknowledge_all(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data

    def read_notifications_by_errand(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Notification]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort criteria are supported.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Notification]
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.notifications.read_notifications_by_errand(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id="errandId",
        )
        """
        _response = self._raw_client.read_notifications_by_errand(
            municipality_id, namespace, errand_id, sort=sort, request_options=request_options
        )
        return _response.data

    def create_notification(
        self,
        municipality_id: str,
        namespace: str,
        errand_id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        errand_id: typing.Optional[str] = OMIT,
        owner_id: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        type: typing.Optional[NotificationType] = OMIT,
        type_display_name: typing.Optional[str] = OMIT,
        sub_type: typing.Optional[NotificationSubType] = OMIT,
        sub_type_display_name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        acknowledged: typing.Optional[bool] = OMIT,
        expires: typing.Optional[dt.datetime] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        modified: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id_ : str

        id : typing.Optional[str]
            Unique identifier

        errand_id : typing.Optional[str]
            Id of the errand the notification belongs to (server-assigned from path)

        owner_id : typing.Optional[str]
            User id of the recipient (the user who should see this notification)

        created_by : typing.Optional[str]
            User or system id that produced the notification. Automatically acknowledged if equal to ownerId.

        type : typing.Optional[NotificationType]
            Notification type

        type_display_name : typing.Optional[str]
            Swedish display name for the notification type

        sub_type : typing.Optional[NotificationSubType]
            Notification sub-type

        sub_type_display_name : typing.Optional[str]
            Swedish display name for the notification sub-type

        description : typing.Optional[str]
            Short human-readable description

        content : typing.Optional[str]
            Optional longer content / body

        acknowledged : typing.Optional[bool]
            Acknowledgement state. On PATCH, null leaves the value unchanged; true/false sets it. The bulk-acknowledge endpoint flips this to true for every notification on an errand.

        expires : typing.Optional[dt.datetime]
            Timestamp after which the notification is eligible for cleanup (server-assigned)

        created : typing.Optional[dt.datetime]
            Creation timestamp (server-assigned)

        modified : typing.Optional[dt.datetime]
            Last-modified timestamp (server-assigned)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.notifications.create_notification(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id_="errandId",
        )
        """
        _response = self._raw_client.create_notification(
            municipality_id,
            namespace,
            errand_id_,
            id=id,
            errand_id=errand_id,
            owner_id=owner_id,
            created_by=created_by,
            type=type,
            type_display_name=type_display_name,
            sub_type=sub_type,
            sub_type_display_name=sub_type_display_name,
            description=description,
            content=content,
            acknowledged=acknowledged,
            expires=expires,
            created=created,
            modified=modified,
            request_options=request_options,
        )
        return _response.data

    def read_notification(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        notification_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Notification:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        notification_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Notification
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.notifications.read_notification(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id="errandId",
            notification_id="notificationId",
        )
        """
        _response = self._raw_client.read_notification(
            municipality_id, namespace, errand_id, notification_id, request_options=request_options
        )
        return _response.data

    def delete_notification(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        notification_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        notification_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.notifications.delete_notification(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id="errandId",
            notification_id="notificationId",
        )
        """
        _response = self._raw_client.delete_notification(
            municipality_id, namespace, errand_id, notification_id, request_options=request_options
        )
        return _response.data

    def update_notification(
        self,
        municipality_id: str,
        namespace: str,
        errand_id_: str,
        notification_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        errand_id: typing.Optional[str] = OMIT,
        owner_id: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        type: typing.Optional[NotificationType] = OMIT,
        type_display_name: typing.Optional[str] = OMIT,
        sub_type: typing.Optional[NotificationSubType] = OMIT,
        sub_type_display_name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        acknowledged: typing.Optional[bool] = OMIT,
        expires: typing.Optional[dt.datetime] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        modified: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Partial update. Only `acknowledged`, `description`, `content`, `type`, and `subType` are honoured; other fields in the body are ignored.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id_ : str

        notification_id : str

        id : typing.Optional[str]
            Unique identifier

        errand_id : typing.Optional[str]
            Id of the errand the notification belongs to (server-assigned from path)

        owner_id : typing.Optional[str]
            User id of the recipient (the user who should see this notification)

        created_by : typing.Optional[str]
            User or system id that produced the notification. Automatically acknowledged if equal to ownerId.

        type : typing.Optional[NotificationType]
            Notification type

        type_display_name : typing.Optional[str]
            Swedish display name for the notification type

        sub_type : typing.Optional[NotificationSubType]
            Notification sub-type

        sub_type_display_name : typing.Optional[str]
            Swedish display name for the notification sub-type

        description : typing.Optional[str]
            Short human-readable description

        content : typing.Optional[str]
            Optional longer content / body

        acknowledged : typing.Optional[bool]
            Acknowledgement state. On PATCH, null leaves the value unchanged; true/false sets it. The bulk-acknowledge endpoint flips this to true for every notification on an errand.

        expires : typing.Optional[dt.datetime]
            Timestamp after which the notification is eligible for cleanup (server-assigned)

        created : typing.Optional[dt.datetime]
            Creation timestamp (server-assigned)

        modified : typing.Optional[dt.datetime]
            Last-modified timestamp (server-assigned)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.notifications.update_notification(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            errand_id_="errandId",
            notification_id="notificationId",
        )
        """
        _response = self._raw_client.update_notification(
            municipality_id,
            namespace,
            errand_id_,
            notification_id,
            id=id,
            errand_id=errand_id,
            owner_id=owner_id,
            created_by=created_by,
            type=type,
            type_display_name=type_display_name,
            sub_type=sub_type,
            sub_type_display_name=sub_type_display_name,
            description=description,
            content=content,
            acknowledged=acknowledged,
            expires=expires,
            created=created,
            modified=modified,
            request_options=request_options,
        )
        return _response.data

    def read_notifications_by_owner(
        self,
        municipality_id: str,
        namespace: str,
        *,
        owner_id: str,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Notification]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        owner_id : str
            Recipient user id

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort criteria are supported.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Notification]
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.notifications.read_notifications_by_owner(
            municipality_id="municipalityId",
            namespace="MY_NAMESPACE",
            owner_id="jane01doe",
        )
        """
        _response = self._raw_client.read_notifications_by_owner(
            municipality_id, namespace, owner_id=owner_id, sort=sort, request_options=request_options
        )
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

    async def acknowledge_all(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Sets `acknowledged=true` on every unacknowledged notification belonging to the errand.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.notifications.acknowledge_all(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.acknowledge_all(
            municipality_id, namespace, errand_id, request_options=request_options
        )
        return _response.data

    async def read_notifications_by_errand(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Notification]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort criteria are supported.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Notification]
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.notifications.read_notifications_by_errand(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_notifications_by_errand(
            municipality_id, namespace, errand_id, sort=sort, request_options=request_options
        )
        return _response.data

    async def create_notification(
        self,
        municipality_id: str,
        namespace: str,
        errand_id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        errand_id: typing.Optional[str] = OMIT,
        owner_id: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        type: typing.Optional[NotificationType] = OMIT,
        type_display_name: typing.Optional[str] = OMIT,
        sub_type: typing.Optional[NotificationSubType] = OMIT,
        sub_type_display_name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        acknowledged: typing.Optional[bool] = OMIT,
        expires: typing.Optional[dt.datetime] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        modified: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id_ : str

        id : typing.Optional[str]
            Unique identifier

        errand_id : typing.Optional[str]
            Id of the errand the notification belongs to (server-assigned from path)

        owner_id : typing.Optional[str]
            User id of the recipient (the user who should see this notification)

        created_by : typing.Optional[str]
            User or system id that produced the notification. Automatically acknowledged if equal to ownerId.

        type : typing.Optional[NotificationType]
            Notification type

        type_display_name : typing.Optional[str]
            Swedish display name for the notification type

        sub_type : typing.Optional[NotificationSubType]
            Notification sub-type

        sub_type_display_name : typing.Optional[str]
            Swedish display name for the notification sub-type

        description : typing.Optional[str]
            Short human-readable description

        content : typing.Optional[str]
            Optional longer content / body

        acknowledged : typing.Optional[bool]
            Acknowledgement state. On PATCH, null leaves the value unchanged; true/false sets it. The bulk-acknowledge endpoint flips this to true for every notification on an errand.

        expires : typing.Optional[dt.datetime]
            Timestamp after which the notification is eligible for cleanup (server-assigned)

        created : typing.Optional[dt.datetime]
            Creation timestamp (server-assigned)

        modified : typing.Optional[dt.datetime]
            Last-modified timestamp (server-assigned)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.notifications.create_notification(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id_="errandId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_notification(
            municipality_id,
            namespace,
            errand_id_,
            id=id,
            errand_id=errand_id,
            owner_id=owner_id,
            created_by=created_by,
            type=type,
            type_display_name=type_display_name,
            sub_type=sub_type,
            sub_type_display_name=sub_type_display_name,
            description=description,
            content=content,
            acknowledged=acknowledged,
            expires=expires,
            created=created,
            modified=modified,
            request_options=request_options,
        )
        return _response.data

    async def read_notification(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        notification_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Notification:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        notification_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Notification
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.notifications.read_notification(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id="errandId",
                notification_id="notificationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_notification(
            municipality_id, namespace, errand_id, notification_id, request_options=request_options
        )
        return _response.data

    async def delete_notification(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        notification_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id : str

        notification_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.notifications.delete_notification(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id="errandId",
                notification_id="notificationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_notification(
            municipality_id, namespace, errand_id, notification_id, request_options=request_options
        )
        return _response.data

    async def update_notification(
        self,
        municipality_id: str,
        namespace: str,
        errand_id_: str,
        notification_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        errand_id: typing.Optional[str] = OMIT,
        owner_id: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        type: typing.Optional[NotificationType] = OMIT,
        type_display_name: typing.Optional[str] = OMIT,
        sub_type: typing.Optional[NotificationSubType] = OMIT,
        sub_type_display_name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        content: typing.Optional[str] = OMIT,
        acknowledged: typing.Optional[bool] = OMIT,
        expires: typing.Optional[dt.datetime] = OMIT,
        created: typing.Optional[dt.datetime] = OMIT,
        modified: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Partial update. Only `acknowledged`, `description`, `content`, `type`, and `subType` are honoured; other fields in the body are ignored.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        errand_id_ : str

        notification_id : str

        id : typing.Optional[str]
            Unique identifier

        errand_id : typing.Optional[str]
            Id of the errand the notification belongs to (server-assigned from path)

        owner_id : typing.Optional[str]
            User id of the recipient (the user who should see this notification)

        created_by : typing.Optional[str]
            User or system id that produced the notification. Automatically acknowledged if equal to ownerId.

        type : typing.Optional[NotificationType]
            Notification type

        type_display_name : typing.Optional[str]
            Swedish display name for the notification type

        sub_type : typing.Optional[NotificationSubType]
            Notification sub-type

        sub_type_display_name : typing.Optional[str]
            Swedish display name for the notification sub-type

        description : typing.Optional[str]
            Short human-readable description

        content : typing.Optional[str]
            Optional longer content / body

        acknowledged : typing.Optional[bool]
            Acknowledgement state. On PATCH, null leaves the value unchanged; true/false sets it. The bulk-acknowledge endpoint flips this to true for every notification on an errand.

        expires : typing.Optional[dt.datetime]
            Timestamp after which the notification is eligible for cleanup (server-assigned)

        created : typing.Optional[dt.datetime]
            Creation timestamp (server-assigned)

        modified : typing.Optional[dt.datetime]
            Last-modified timestamp (server-assigned)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.notifications.update_notification(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                errand_id_="errandId",
                notification_id="notificationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_notification(
            municipality_id,
            namespace,
            errand_id_,
            notification_id,
            id=id,
            errand_id=errand_id,
            owner_id=owner_id,
            created_by=created_by,
            type=type,
            type_display_name=type_display_name,
            sub_type=sub_type,
            sub_type_display_name=sub_type_display_name,
            description=description,
            content=content,
            acknowledged=acknowledged,
            expires=expires,
            created=created,
            modified=modified,
            request_options=request_options,
        )
        return _response.data

    async def read_notifications_by_owner(
        self,
        municipality_id: str,
        namespace: str,
        *,
        owner_id: str,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Notification]:
        """
        Parameters
        ----------
        municipality_id : str

        namespace : str

        owner_id : str
            Recipient user id

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sorting criteria in the format: property,(asc|desc). Default sort order is ascending. Multiple sort criteria are supported.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Notification]
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.notifications.read_notifications_by_owner(
                municipality_id="municipalityId",
                namespace="MY_NAMESPACE",
                owner_id="jane01doe",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_notifications_by_owner(
            municipality_id, namespace, owner_id=owner_id, sort=sort, request_options=request_options
        )
        return _response.data
