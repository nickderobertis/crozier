

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.admin_config_smtp_transport_dto import AdminConfigSmtpTransportDto
from ..types.notification_dto import NotificationDto
from ..types.notification_level import NotificationLevel
from ..types.notification_type import NotificationType
from ..types.template_response_dto import TemplateResponseDto
from ..types.test_email_response_dto import TestEmailResponseDto
from .raw_client import AsyncRawNotificationsAdminClient, RawNotificationsAdminClient


OMIT = typing.cast(typing.Any, ...)


class NotificationsAdminClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawNotificationsAdminClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawNotificationsAdminClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawNotificationsAdminClient
        """
        return self._raw_client

    def create_notification(
        self,
        *,
        title: str,
        user_id: str,
        data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        description: typing.Optional[str] = OMIT,
        level: typing.Optional[NotificationLevel] = OMIT,
        read_at: typing.Optional[dt.datetime] = OMIT,
        type: typing.Optional[NotificationType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NotificationDto:
        """
        Create a new notification for a specific user.

        Parameters
        ----------
        title : str
            Notification title

        user_id : str
            User ID to send notification to

        data : typing.Optional[typing.Dict[str, typing.Any]]
            Additional notification data

        description : typing.Optional[str]
            Notification description

        level : typing.Optional[NotificationLevel]

        read_at : typing.Optional[dt.datetime]
            Date when notification was read

        type : typing.Optional[NotificationType]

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
        client.notifications_admin.create_notification(
            title="title",
            user_id="userId",
        )
        """
        _response = self._raw_client.create_notification(
            title=title,
            user_id=user_id,
            data=data,
            description=description,
            level=level,
            read_at=read_at,
            type=type,
            request_options=request_options,
        )
        return _response.data

    def get_notification_template_admin(
        self, name: str, *, template: str, request_options: typing.Optional[RequestOptions] = None
    ) -> TemplateResponseDto:
        """
        Retrieve a preview of the provided email template.

        Parameters
        ----------
        name : str

        template : str
            Template name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.notifications_admin.get_notification_template_admin(
            name="name",
            template="template",
        )
        """
        _response = self._raw_client.get_notification_template_admin(
            name, template=template, request_options=request_options
        )
        return _response.data

    def send_test_email_admin(
        self,
        *,
        enabled: bool,
        from_: str,
        reply_to: str,
        transport: AdminConfigSmtpTransportDto,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TestEmailResponseDto:
        """
        Send a test email using the provided SMTP configuration.

        Parameters
        ----------
        enabled : bool
            Whether SMTP email notifications are enabled

        from_ : str
            Email address to send from

        reply_to : str
            Email address for replies

        transport : AdminConfigSmtpTransportDto

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TestEmailResponseDto


        Examples
        --------
        from fern import AdminConfigSmtpTransportDto, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.notifications_admin.send_test_email_admin(
            enabled=True,
            from_="from",
            reply_to="replyTo",
            transport=AdminConfigSmtpTransportDto(
                host="host",
                ignore_cert=True,
                password="password",
                port=1,
                secure=True,
                username="username",
            ),
        )
        """
        _response = self._raw_client.send_test_email_admin(
            enabled=enabled, from_=from_, reply_to=reply_to, transport=transport, request_options=request_options
        )
        return _response.data


class AsyncNotificationsAdminClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawNotificationsAdminClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawNotificationsAdminClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawNotificationsAdminClient
        """
        return self._raw_client

    async def create_notification(
        self,
        *,
        title: str,
        user_id: str,
        data: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        description: typing.Optional[str] = OMIT,
        level: typing.Optional[NotificationLevel] = OMIT,
        read_at: typing.Optional[dt.datetime] = OMIT,
        type: typing.Optional[NotificationType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NotificationDto:
        """
        Create a new notification for a specific user.

        Parameters
        ----------
        title : str
            Notification title

        user_id : str
            User ID to send notification to

        data : typing.Optional[typing.Dict[str, typing.Any]]
            Additional notification data

        description : typing.Optional[str]
            Notification description

        level : typing.Optional[NotificationLevel]

        read_at : typing.Optional[dt.datetime]
            Date when notification was read

        type : typing.Optional[NotificationType]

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
            await client.notifications_admin.create_notification(
                title="title",
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_notification(
            title=title,
            user_id=user_id,
            data=data,
            description=description,
            level=level,
            read_at=read_at,
            type=type,
            request_options=request_options,
        )
        return _response.data

    async def get_notification_template_admin(
        self, name: str, *, template: str, request_options: typing.Optional[RequestOptions] = None
    ) -> TemplateResponseDto:
        """
        Retrieve a preview of the provided email template.

        Parameters
        ----------
        name : str

        template : str
            Template name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TemplateResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.notifications_admin.get_notification_template_admin(
                name="name",
                template="template",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_notification_template_admin(
            name, template=template, request_options=request_options
        )
        return _response.data

    async def send_test_email_admin(
        self,
        *,
        enabled: bool,
        from_: str,
        reply_to: str,
        transport: AdminConfigSmtpTransportDto,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TestEmailResponseDto:
        """
        Send a test email using the provided SMTP configuration.

        Parameters
        ----------
        enabled : bool
            Whether SMTP email notifications are enabled

        from_ : str
            Email address to send from

        reply_to : str
            Email address for replies

        transport : AdminConfigSmtpTransportDto

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TestEmailResponseDto


        Examples
        --------
        import asyncio

        from fern import AdminConfigSmtpTransportDto, AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.notifications_admin.send_test_email_admin(
                enabled=True,
                from_="from",
                reply_to="replyTo",
                transport=AdminConfigSmtpTransportDto(
                    host="host",
                    ignore_cert=True,
                    password="password",
                    port=1,
                    secure=True,
                    username="username",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.send_test_email_admin(
            enabled=enabled, from_=from_, reply_to=reply_to, transport=transport, request_options=request_options
        )
        return _response.data
