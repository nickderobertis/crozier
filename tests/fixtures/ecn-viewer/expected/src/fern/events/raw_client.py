

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.internal_server_error import InternalServerError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.event_delete_response import EventDeleteResponse
from ..types.event_list_response import EventListResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawEventsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_events(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        start_time: typing.Optional[str] = None,
        end_time: typing.Optional[str] = None,
        endpoint_type: typing.Optional[str] = None,
        resource_type: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        method: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        actor_id: typing.Optional[str] = None,
        event_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EventListResponse]:
        """
        Retrieve audit events with optional filters and pagination.

        Parameters
        ----------
        limit : typing.Optional[int]
            Maximum number of events to return (default 200, max 1000)

        offset : typing.Optional[int]
            Number of events to skip before collecting results

        start_time : typing.Optional[str]
            Start of time range (Unix timestamp in ms or ISO 8601)

        end_time : typing.Optional[str]
            End of time range (Unix timestamp in ms or ISO 8601)

        endpoint_type : typing.Optional[str]
            Filter by endpoint type (agent or user)

        resource_type : typing.Optional[str]
            Filter by resource type (agent, microservice, etc.)

        status : typing.Optional[str]
            Filter by status (SUCCESS or FAILED)

        method : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by HTTP/WS method(s)

        actor_id : typing.Optional[str]
            Filter by actor identifier (username or fog UUID)

        event_type : typing.Optional[str]
            Filter by event type (HTTP, WS_CONNECT, WS_DISCONNECT)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EventListResponse]
            Events list
        """
        _response = self._client_wrapper.httpx_client.request(
            "events",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
                "startTime": start_time,
                "endTime": end_time,
                "endpointType": endpoint_type,
                "resourceType": resource_type,
                "status": status,
                "method": method,
                "actorId": actor_id,
                "eventType": event_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EventListResponse,
                    parse_obj_as(
                        type_=EventListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def delete_events(
        self, *, days: int, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EventDeleteResponse]:
        """
        Delete all events when `days` is 0, or delete events older than the provided number of days.

        Parameters
        ----------
        days : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EventDeleteResponse]
            Deletion summary
        """
        _response = self._client_wrapper.httpx_client.request(
            "events",
            method="DELETE",
            json={
                "days": days,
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
                    EventDeleteResponse,
                    parse_obj_as(
                        type_=EventDeleteResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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


class AsyncRawEventsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_events(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        start_time: typing.Optional[str] = None,
        end_time: typing.Optional[str] = None,
        endpoint_type: typing.Optional[str] = None,
        resource_type: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        method: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        actor_id: typing.Optional[str] = None,
        event_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EventListResponse]:
        """
        Retrieve audit events with optional filters and pagination.

        Parameters
        ----------
        limit : typing.Optional[int]
            Maximum number of events to return (default 200, max 1000)

        offset : typing.Optional[int]
            Number of events to skip before collecting results

        start_time : typing.Optional[str]
            Start of time range (Unix timestamp in ms or ISO 8601)

        end_time : typing.Optional[str]
            End of time range (Unix timestamp in ms or ISO 8601)

        endpoint_type : typing.Optional[str]
            Filter by endpoint type (agent or user)

        resource_type : typing.Optional[str]
            Filter by resource type (agent, microservice, etc.)

        status : typing.Optional[str]
            Filter by status (SUCCESS or FAILED)

        method : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by HTTP/WS method(s)

        actor_id : typing.Optional[str]
            Filter by actor identifier (username or fog UUID)

        event_type : typing.Optional[str]
            Filter by event type (HTTP, WS_CONNECT, WS_DISCONNECT)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EventListResponse]
            Events list
        """
        _response = await self._client_wrapper.httpx_client.request(
            "events",
            method="GET",
            params={
                "limit": limit,
                "offset": offset,
                "startTime": start_time,
                "endTime": end_time,
                "endpointType": endpoint_type,
                "resourceType": resource_type,
                "status": status,
                "method": method,
                "actorId": actor_id,
                "eventType": event_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EventListResponse,
                    parse_obj_as(
                        type_=EventListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def delete_events(
        self, *, days: int, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EventDeleteResponse]:
        """
        Delete all events when `days` is 0, or delete events older than the provided number of days.

        Parameters
        ----------
        days : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EventDeleteResponse]
            Deletion summary
        """
        _response = await self._client_wrapper.httpx_client.request(
            "events",
            method="DELETE",
            json={
                "days": days,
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
                    EventDeleteResponse,
                    parse_obj_as(
                        type_=EventDeleteResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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
