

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
from ..types.event import Event
from ..types.get_workspaces_ws_id_events_request_created_at import GetWorkspacesWsIdEventsRequestCreatedAt
from ..types.get_workspaces_ws_id_events_request_ingested_at import GetWorkspacesWsIdEventsRequestIngestedAt
from .types.get_workspaces_ws_id_events_request_sort import GetWorkspacesWsIdEventsRequestSort
from .types.get_workspaces_ws_id_events_response_one import GetWorkspacesWsIdEventsResponseOne
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawEventClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_events(
        self,
        ws_id: str,
        *,
        page_no: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[GetWorkspacesWsIdEventsRequestSort] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        created_at: typing.Optional[GetWorkspacesWsIdEventsRequestCreatedAt] = None,
        event_type: typing.Optional[str] = None,
        unique_id: typing.Optional[str] = None,
        ingested_at: typing.Optional[GetWorkspacesWsIdEventsRequestIngestedAt] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetWorkspacesWsIdEventsResponseOne]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        page_no : typing.Optional[int]

        page_size : typing.Optional[int]

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.

        sort : typing.Optional[GetWorkspacesWsIdEventsRequestSort]
            Only id.asc and id.desc are supported.

        after : typing.Optional[str]
            A cursor for use in pagination.

        before : typing.Optional[str]
            A cursor for use in pagination.

        created_at : typing.Optional[GetWorkspacesWsIdEventsRequestCreatedAt]
            created_at filter (unix time in milliseconds).

        event_type : typing.Optional[str]
            event_type filter

        unique_id : typing.Optional[str]
            unique_id filter

        ingested_at : typing.Optional[GetWorkspacesWsIdEventsRequestIngestedAt]
            ingested_at filter (unix time in milliseconds).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetWorkspacesWsIdEventsResponseOne]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/events",
            method="GET",
            params={
                "page_no": page_no,
                "page_size": page_size,
                "limit": limit,
                "sort": sort,
                "after": after,
                "before": before,
                "created_at": convert_and_respect_annotation_metadata(
                    object_=created_at, annotation=GetWorkspacesWsIdEventsRequestCreatedAt, direction="write"
                ),
                "event_type": event_type,
                "unique_id": unique_id,
                "ingested_at": convert_and_respect_annotation_metadata(
                    object_=ingested_at, annotation=GetWorkspacesWsIdEventsRequestIngestedAt, direction="write"
                ),
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetWorkspacesWsIdEventsResponseOne,
                    parse_obj_as(
                        type_=GetWorkspacesWsIdEventsResponseOne,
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

    def create_an_event(
        self,
        ws_id: str,
        *,
        event_type: str,
        data: typing.Dict[str, typing.Any],
        id: typing.Optional[str] = OMIT,
        ingested_at: typing.Optional[int] = OMIT,
        unique_id: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Event]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        event_type : str

        data : typing.Dict[str, typing.Any]

        id : typing.Optional[str]

        ingested_at : typing.Optional[int]
            The time the event was ingested

        unique_id : typing.Optional[str]
            The unique id used to de-duplication

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Event]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/events",
            method="POST",
            json={
                "id": id,
                "event_type": event_type,
                "data": data,
                "ingested_at": ingested_at,
                "unique_id": unique_id,
                "created_at": created_at,
                "updated_at": updated_at,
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
                    Event,
                    parse_obj_as(
                        type_=Event,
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

    def retrieve_an_event(
        self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Event]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Event]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/events/{encode_path_param(id)}",
            method="GET",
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def manually_retry_an_event(
        self, ws_id: str, id: str, *, endpoint_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id : str

        endpoint_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/events/{encode_path_param(id)}/retry",
            method="POST",
            params={
                "endpoint_id": endpoint_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawEventClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_events(
        self,
        ws_id: str,
        *,
        page_no: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[GetWorkspacesWsIdEventsRequestSort] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        created_at: typing.Optional[GetWorkspacesWsIdEventsRequestCreatedAt] = None,
        event_type: typing.Optional[str] = None,
        unique_id: typing.Optional[str] = None,
        ingested_at: typing.Optional[GetWorkspacesWsIdEventsRequestIngestedAt] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetWorkspacesWsIdEventsResponseOne]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        page_no : typing.Optional[int]

        page_size : typing.Optional[int]

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.

        sort : typing.Optional[GetWorkspacesWsIdEventsRequestSort]
            Only id.asc and id.desc are supported.

        after : typing.Optional[str]
            A cursor for use in pagination.

        before : typing.Optional[str]
            A cursor for use in pagination.

        created_at : typing.Optional[GetWorkspacesWsIdEventsRequestCreatedAt]
            created_at filter (unix time in milliseconds).

        event_type : typing.Optional[str]
            event_type filter

        unique_id : typing.Optional[str]
            unique_id filter

        ingested_at : typing.Optional[GetWorkspacesWsIdEventsRequestIngestedAt]
            ingested_at filter (unix time in milliseconds).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetWorkspacesWsIdEventsResponseOne]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/events",
            method="GET",
            params={
                "page_no": page_no,
                "page_size": page_size,
                "limit": limit,
                "sort": sort,
                "after": after,
                "before": before,
                "created_at": convert_and_respect_annotation_metadata(
                    object_=created_at, annotation=GetWorkspacesWsIdEventsRequestCreatedAt, direction="write"
                ),
                "event_type": event_type,
                "unique_id": unique_id,
                "ingested_at": convert_and_respect_annotation_metadata(
                    object_=ingested_at, annotation=GetWorkspacesWsIdEventsRequestIngestedAt, direction="write"
                ),
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetWorkspacesWsIdEventsResponseOne,
                    parse_obj_as(
                        type_=GetWorkspacesWsIdEventsResponseOne,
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

    async def create_an_event(
        self,
        ws_id: str,
        *,
        event_type: str,
        data: typing.Dict[str, typing.Any],
        id: typing.Optional[str] = OMIT,
        ingested_at: typing.Optional[int] = OMIT,
        unique_id: typing.Optional[str] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Event]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        event_type : str

        data : typing.Dict[str, typing.Any]

        id : typing.Optional[str]

        ingested_at : typing.Optional[int]
            The time the event was ingested

        unique_id : typing.Optional[str]
            The unique id used to de-duplication

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Event]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/events",
            method="POST",
            json={
                "id": id,
                "event_type": event_type,
                "data": data,
                "ingested_at": ingested_at,
                "unique_id": unique_id,
                "created_at": created_at,
                "updated_at": updated_at,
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
                    Event,
                    parse_obj_as(
                        type_=Event,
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

    async def retrieve_an_event(
        self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Event]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Event]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/events/{encode_path_param(id)}",
            method="GET",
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def manually_retry_an_event(
        self, ws_id: str, id: str, *, endpoint_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id : str

        endpoint_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/events/{encode_path_param(id)}/retry",
            method="POST",
            params={
                "endpoint_id": endpoint_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
