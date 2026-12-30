

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.admin_config_smtp_transport_dto import AdminConfigSmtpTransportDto
from ..types.notification_dto import NotificationDto
from ..types.notification_level import NotificationLevel
from ..types.notification_type import NotificationType
from ..types.template_response_dto import TemplateResponseDto
from ..types.test_email_response_dto import TestEmailResponseDto
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawNotificationsAdminClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> HttpResponse[NotificationDto]:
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
        HttpResponse[NotificationDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "admin/notifications",
            method="POST",
            json={
                "data": data,
                "description": description,
                "level": level,
                "readAt": read_at,
                "title": title,
                "type": type,
                "userId": user_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NotificationDto,
                    parse_obj_as(
                        type_=NotificationDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_notification_template_admin(
        self, name: str, *, template: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TemplateResponseDto]:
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
        HttpResponse[TemplateResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"admin/notifications/templates/{encode_path_param(name)}",
            method="POST",
            json={
                "template": template,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TemplateResponseDto,
                    parse_obj_as(
                        type_=TemplateResponseDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def send_test_email_admin(
        self,
        *,
        enabled: bool,
        from_: str,
        reply_to: str,
        transport: AdminConfigSmtpTransportDto,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TestEmailResponseDto]:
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
        HttpResponse[TestEmailResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "admin/notifications/test-email",
            method="POST",
            json={
                "enabled": enabled,
                "from": from_,
                "replyTo": reply_to,
                "transport": convert_and_respect_annotation_metadata(
                    object_=transport, annotation=AdminConfigSmtpTransportDto, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TestEmailResponseDto,
                    parse_obj_as(
                        type_=TestEmailResponseDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawNotificationsAdminClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> AsyncHttpResponse[NotificationDto]:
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
        AsyncHttpResponse[NotificationDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "admin/notifications",
            method="POST",
            json={
                "data": data,
                "description": description,
                "level": level,
                "readAt": read_at,
                "title": title,
                "type": type,
                "userId": user_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NotificationDto,
                    parse_obj_as(
                        type_=NotificationDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_notification_template_admin(
        self, name: str, *, template: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TemplateResponseDto]:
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
        AsyncHttpResponse[TemplateResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"admin/notifications/templates/{encode_path_param(name)}",
            method="POST",
            json={
                "template": template,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TemplateResponseDto,
                    parse_obj_as(
                        type_=TemplateResponseDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def send_test_email_admin(
        self,
        *,
        enabled: bool,
        from_: str,
        reply_to: str,
        transport: AdminConfigSmtpTransportDto,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TestEmailResponseDto]:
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
        AsyncHttpResponse[TestEmailResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "admin/notifications/test-email",
            method="POST",
            json={
                "enabled": enabled,
                "from": from_,
                "replyTo": reply_to,
                "transport": convert_and_respect_annotation_metadata(
                    object_=transport, annotation=AdminConfigSmtpTransportDto, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TestEmailResponseDto,
                    parse_obj_as(
                        type_=TestEmailResponseDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
