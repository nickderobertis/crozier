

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
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.event import Event
from ..types.event_paginated_result import EventPaginatedResult
from ..types.internal_server_error_body import InternalServerErrorBody
from ..types.not_found import NotFound
from ..types.operator import Operator
from ..types.unauthorized import Unauthorized
from .types.list_events_request_dir import ListEventsRequestDir
from .types.list_events_request_order_by import ListEventsRequestOrderBy
from pydantic import ValidationError


class RawEventsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_events(
        self,
        *,
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tenant_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        destination_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        topic: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        time: typing.Optional[Operator] = None,
        limit: typing.Optional[int] = None,
        next: typing.Optional[str] = None,
        prev: typing.Optional[str] = None,
        order_by: typing.Optional[ListEventsRequestOrderBy] = None,
        dir: typing.Optional[ListEventsRequestDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EventPaginatedResult]:
        """
        Retrieves a list of events.

        When authenticated with a Tenant JWT, returns only events belonging to that tenant.
        When authenticated with Admin API Key, returns events across all tenants. Use `tenant_id` query parameter to filter by tenant.

        Parameters
        ----------
        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter events by ID(s). Use bracket notation for multiple values (e.g., `id[0]=abc&id[1]=def`).

        tenant_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter events by tenant ID(s). Use bracket notation for multiple values (e.g., `tenant_id[0]=t1&tenant_id[1]=t2`).
            When authenticated with a Tenant JWT, this parameter is ignored and the JWT's tenant is used.
            If not provided with API key auth, returns events from all tenants.

        destination_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter events by matched destination ID(s). Returns events that were routed to the specified destination(s). Use bracket notation for multiple values (e.g., `destination_id[0]=d1&destination_id[1]=d2`).

        topic : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter events by topic(s). Use bracket notation for multiple values (e.g., `topic[0]=user.created&topic[1]=user.updated`).

        time : typing.Optional[Operator]
            Filter events by time range using comparison operators.

        limit : typing.Optional[int]
            Number of items per page (default 100, max 1000).

        next : typing.Optional[str]
            Cursor for next page of results.

        prev : typing.Optional[str]
            Cursor for previous page of results.

        order_by : typing.Optional[ListEventsRequestOrderBy]
            Field to sort by.

        dir : typing.Optional[ListEventsRequestDir]
            Sort direction.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EventPaginatedResult]
            A paginated list of events.
        """
        _response = self._client_wrapper.httpx_client.request(
            "events",
            method="GET",
            params={
                "id": id,
                "tenant_id": tenant_id,
                "destination_id": destination_id,
                "topic": topic,
                "time": convert_and_respect_annotation_metadata(object_=time, annotation=Operator, direction="write"),
                "limit": limit,
                "next": next,
                "prev": prev,
                "order_by": order_by,
                "dir": dir,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EventPaginatedResult,
                    parse_obj_as(
                        type_=EventPaginatedResult,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    def get_event(
        self,
        event_id: str,
        *,
        tenant_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Event]:
        """
        Retrieves details for a specific event.

        When authenticated with a Tenant JWT, only events belonging to that tenant can be accessed.
        When authenticated with Admin API Key, events from any tenant can be accessed.

        Parameters
        ----------
        event_id : str
            The ID of the event.

        tenant_id : typing.Optional[str]
            Filter by tenant ID. Returns 404 if the event does not belong to the specified tenant. Ignored when using Tenant JWT authentication.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Event]
            Event details.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"events/{encode_path_param(event_id)}",
            method="GET",
            params={
                "tenant_id": tenant_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Event,
                    parse_obj_as(
                        type_=Event,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFound,
                        parse_obj_as(
                            type_=NotFound,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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
        id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tenant_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        destination_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        topic: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        time: typing.Optional[Operator] = None,
        limit: typing.Optional[int] = None,
        next: typing.Optional[str] = None,
        prev: typing.Optional[str] = None,
        order_by: typing.Optional[ListEventsRequestOrderBy] = None,
        dir: typing.Optional[ListEventsRequestDir] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EventPaginatedResult]:
        """
        Retrieves a list of events.

        When authenticated with a Tenant JWT, returns only events belonging to that tenant.
        When authenticated with Admin API Key, returns events across all tenants. Use `tenant_id` query parameter to filter by tenant.

        Parameters
        ----------
        id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter events by ID(s). Use bracket notation for multiple values (e.g., `id[0]=abc&id[1]=def`).

        tenant_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter events by tenant ID(s). Use bracket notation for multiple values (e.g., `tenant_id[0]=t1&tenant_id[1]=t2`).
            When authenticated with a Tenant JWT, this parameter is ignored and the JWT's tenant is used.
            If not provided with API key auth, returns events from all tenants.

        destination_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter events by matched destination ID(s). Returns events that were routed to the specified destination(s). Use bracket notation for multiple values (e.g., `destination_id[0]=d1&destination_id[1]=d2`).

        topic : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter events by topic(s). Use bracket notation for multiple values (e.g., `topic[0]=user.created&topic[1]=user.updated`).

        time : typing.Optional[Operator]
            Filter events by time range using comparison operators.

        limit : typing.Optional[int]
            Number of items per page (default 100, max 1000).

        next : typing.Optional[str]
            Cursor for next page of results.

        prev : typing.Optional[str]
            Cursor for previous page of results.

        order_by : typing.Optional[ListEventsRequestOrderBy]
            Field to sort by.

        dir : typing.Optional[ListEventsRequestDir]
            Sort direction.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EventPaginatedResult]
            A paginated list of events.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "events",
            method="GET",
            params={
                "id": id,
                "tenant_id": tenant_id,
                "destination_id": destination_id,
                "topic": topic,
                "time": convert_and_respect_annotation_metadata(object_=time, annotation=Operator, direction="write"),
                "limit": limit,
                "next": next,
                "prev": prev,
                "order_by": order_by,
                "dir": dir,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EventPaginatedResult,
                    parse_obj_as(
                        type_=EventPaginatedResult,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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

    async def get_event(
        self,
        event_id: str,
        *,
        tenant_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Event]:
        """
        Retrieves details for a specific event.

        When authenticated with a Tenant JWT, only events belonging to that tenant can be accessed.
        When authenticated with Admin API Key, events from any tenant can be accessed.

        Parameters
        ----------
        event_id : str
            The ID of the event.

        tenant_id : typing.Optional[str]
            Filter by tenant ID. Returns 404 if the event does not belong to the specified tenant. Ignored when using Tenant JWT authentication.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Event]
            Event details.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"events/{encode_path_param(event_id)}",
            method="GET",
            params={
                "tenant_id": tenant_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Event,
                    parse_obj_as(
                        type_=Event,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        NotFound,
                        parse_obj_as(
                            type_=NotFound,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        InternalServerErrorBody,
                        parse_obj_as(
                            type_=InternalServerErrorBody,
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
