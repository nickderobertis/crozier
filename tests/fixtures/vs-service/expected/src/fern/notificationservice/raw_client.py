

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.google_protobuf_empty import GoogleProtobufEmpty
from ..types.notification_v1list_notifications_response import NotificationV1ListNotificationsResponse
from pydantic import ValidationError


class RawNotificationserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def listnotifications(
        self,
        *,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        order_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[NotificationV1ListNotificationsResponse]:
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
        HttpResponse[NotificationV1ListNotificationsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/notifications",
            method="GET",
            params={
                "page_size": page_size,
                "page_token": page_token,
                "order_by": order_by,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NotificationV1ListNotificationsResponse,
                    parse_obj_as(
                        type_=NotificationV1ListNotificationsResponse,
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

    def markasread(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GoogleProtobufEmpty]:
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
        HttpResponse[GoogleProtobufEmpty]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/notifications/{encode_path_param(id)}:markAsRead",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleProtobufEmpty,
                    parse_obj_as(
                        type_=GoogleProtobufEmpty,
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


class AsyncRawNotificationserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def listnotifications(
        self,
        *,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        order_by: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[NotificationV1ListNotificationsResponse]:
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
        AsyncHttpResponse[NotificationV1ListNotificationsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/notifications",
            method="GET",
            params={
                "page_size": page_size,
                "page_token": page_token,
                "order_by": order_by,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NotificationV1ListNotificationsResponse,
                    parse_obj_as(
                        type_=NotificationV1ListNotificationsResponse,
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

    async def markasread(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GoogleProtobufEmpty]:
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
        AsyncHttpResponse[GoogleProtobufEmpty]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/notifications/{encode_path_param(id)}:markAsRead",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GoogleProtobufEmpty,
                    parse_obj_as(
                        type_=GoogleProtobufEmpty,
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
