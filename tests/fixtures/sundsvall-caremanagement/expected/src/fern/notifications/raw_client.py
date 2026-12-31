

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
from ..errors.bad_request_error import BadRequestError
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..types.bad_request_error_body import BadRequestErrorBody
from ..types.notification import Notification
from ..types.notification_sub_type import NotificationSubType
from ..types.notification_type import NotificationType
from ..types.problem import Problem
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawNotificationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def acknowledge_all(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id)}/notifications/acknowledged",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def read_notifications_by_errand(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Notification]]:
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
        HttpResponse[typing.List[Notification]]
            Successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id)}/notifications",
            method="GET",
            params={
                "sort": sort,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Notification],
                    parse_obj_as(
                        type_=typing.List[Notification],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id_)}/notifications",
            method="POST",
            json={
                "id": id,
                "errandId": errand_id,
                "ownerId": owner_id,
                "createdBy": created_by,
                "type": type,
                "typeDisplayName": type_display_name,
                "subType": sub_type,
                "subTypeDisplayName": sub_type_display_name,
                "description": description,
                "content": content,
                "acknowledged": acknowledged,
                "expires": expires,
                "created": created,
                "modified": modified,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def read_notification(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        notification_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Notification]:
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
        HttpResponse[Notification]
            Successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id)}/notifications/{encode_path_param(notification_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Notification,
                    parse_obj_as(
                        type_=Notification,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_notification(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        notification_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id)}/notifications/{encode_path_param(notification_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id_)}/notifications/{encode_path_param(notification_id)}",
            method="PATCH",
            json={
                "id": id,
                "errandId": errand_id,
                "ownerId": owner_id,
                "createdBy": created_by,
                "type": type,
                "typeDisplayName": type_display_name,
                "subType": sub_type,
                "subTypeDisplayName": sub_type_display_name,
                "description": description,
                "content": content,
                "acknowledged": acknowledged,
                "expires": expires,
                "created": created,
                "modified": modified,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def read_notifications_by_owner(
        self,
        municipality_id: str,
        namespace: str,
        *,
        owner_id: str,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Notification]]:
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
        HttpResponse[typing.List[Notification]]
            Successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/notifications",
            method="GET",
            params={
                "ownerId": owner_id,
                "sort": sort,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Notification],
                    parse_obj_as(
                        type_=typing.List[Notification],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawNotificationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def acknowledge_all(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id)}/notifications/acknowledged",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def read_notifications_by_errand(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        *,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Notification]]:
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
        AsyncHttpResponse[typing.List[Notification]]
            Successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id)}/notifications",
            method="GET",
            params={
                "sort": sort,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Notification],
                    parse_obj_as(
                        type_=typing.List[Notification],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id_)}/notifications",
            method="POST",
            json={
                "id": id,
                "errandId": errand_id,
                "ownerId": owner_id,
                "createdBy": created_by,
                "type": type,
                "typeDisplayName": type_display_name,
                "subType": sub_type,
                "subTypeDisplayName": sub_type_display_name,
                "description": description,
                "content": content,
                "acknowledged": acknowledged,
                "expires": expires,
                "created": created,
                "modified": modified,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def read_notification(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        notification_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Notification]:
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
        AsyncHttpResponse[Notification]
            Successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id)}/notifications/{encode_path_param(notification_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Notification,
                    parse_obj_as(
                        type_=Notification,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_notification(
        self,
        municipality_id: str,
        namespace: str,
        errand_id: str,
        notification_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id)}/notifications/{encode_path_param(notification_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/errands/{encode_path_param(errand_id_)}/notifications/{encode_path_param(notification_id)}",
            method="PATCH",
            json={
                "id": id,
                "errandId": errand_id,
                "ownerId": owner_id,
                "createdBy": created_by,
                "type": type,
                "typeDisplayName": type_display_name,
                "subType": sub_type,
                "subTypeDisplayName": sub_type_display_name,
                "description": description,
                "content": content,
                "acknowledged": acknowledged,
                "expires": expires,
                "created": created,
                "modified": modified,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def read_notifications_by_owner(
        self,
        municipality_id: str,
        namespace: str,
        *,
        owner_id: str,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Notification]]:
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
        AsyncHttpResponse[typing.List[Notification]]
            Successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"{encode_path_param(municipality_id)}/{encode_path_param(namespace)}/notifications",
            method="GET",
            params={
                "ownerId": owner_id,
                "sort": sort,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Notification],
                    parse_obj_as(
                        type_=typing.List[Notification],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Problem,
                        parse_obj_as(
                            type_=Problem,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
