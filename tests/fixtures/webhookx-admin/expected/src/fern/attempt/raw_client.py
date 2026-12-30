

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
from ..types.attempt import Attempt
from ..types.get_workspaces_ws_id_attempts_request_attempted_at import GetWorkspacesWsIdAttemptsRequestAttemptedAt
from ..types.get_workspaces_ws_id_attempts_request_created_at import GetWorkspacesWsIdAttemptsRequestCreatedAt
from .types.get_workspaces_ws_id_attempts_request_sort import GetWorkspacesWsIdAttemptsRequestSort
from .types.get_workspaces_ws_id_attempts_response_one import GetWorkspacesWsIdAttemptsResponseOne
from pydantic import ValidationError


class RawAttemptClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_webhook_attempts(
        self,
        ws_id: str,
        *,
        page_no: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[GetWorkspacesWsIdAttemptsRequestSort] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        created_at: typing.Optional[GetWorkspacesWsIdAttemptsRequestCreatedAt] = None,
        event_id: typing.Optional[str] = None,
        endpoint_id: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        attempted_at: typing.Optional[GetWorkspacesWsIdAttemptsRequestAttemptedAt] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetWorkspacesWsIdAttemptsResponseOne]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        page_no : typing.Optional[int]

        page_size : typing.Optional[int]

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.

        sort : typing.Optional[GetWorkspacesWsIdAttemptsRequestSort]
            Only id.asc and id.desc are supported.

        after : typing.Optional[str]
            A cursor for use in pagination.

        before : typing.Optional[str]
            A cursor for use in pagination.

        created_at : typing.Optional[GetWorkspacesWsIdAttemptsRequestCreatedAt]
            created_at filter (unix time in milliseconds).

        event_id : typing.Optional[str]
            event_id filter

        endpoint_id : typing.Optional[str]
            endpoint_id filter

        status : typing.Optional[str]
            status filter

        attempted_at : typing.Optional[GetWorkspacesWsIdAttemptsRequestAttemptedAt]
            attempted_at filter (unix time in milliseconds).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetWorkspacesWsIdAttemptsResponseOne]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/attempts",
            method="GET",
            params={
                "page_no": page_no,
                "page_size": page_size,
                "limit": limit,
                "sort": sort,
                "after": after,
                "before": before,
                "created_at": convert_and_respect_annotation_metadata(
                    object_=created_at, annotation=GetWorkspacesWsIdAttemptsRequestCreatedAt, direction="write"
                ),
                "event_id": event_id,
                "endpoint_id": endpoint_id,
                "status": status,
                "attempted_at": convert_and_respect_annotation_metadata(
                    object_=attempted_at, annotation=GetWorkspacesWsIdAttemptsRequestAttemptedAt, direction="write"
                ),
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetWorkspacesWsIdAttemptsResponseOne,
                    parse_obj_as(
                        type_=GetWorkspacesWsIdAttemptsResponseOne,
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

    def retrieve_a_webhook_attempt(
        self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Attempt]:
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
        HttpResponse[Attempt]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/attempts/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Attempt,
                    parse_obj_as(
                        type_=Attempt,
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


class AsyncRawAttemptClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_webhook_attempts(
        self,
        ws_id: str,
        *,
        page_no: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[GetWorkspacesWsIdAttemptsRequestSort] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        created_at: typing.Optional[GetWorkspacesWsIdAttemptsRequestCreatedAt] = None,
        event_id: typing.Optional[str] = None,
        endpoint_id: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        attempted_at: typing.Optional[GetWorkspacesWsIdAttemptsRequestAttemptedAt] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetWorkspacesWsIdAttemptsResponseOne]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        page_no : typing.Optional[int]

        page_size : typing.Optional[int]

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.

        sort : typing.Optional[GetWorkspacesWsIdAttemptsRequestSort]
            Only id.asc and id.desc are supported.

        after : typing.Optional[str]
            A cursor for use in pagination.

        before : typing.Optional[str]
            A cursor for use in pagination.

        created_at : typing.Optional[GetWorkspacesWsIdAttemptsRequestCreatedAt]
            created_at filter (unix time in milliseconds).

        event_id : typing.Optional[str]
            event_id filter

        endpoint_id : typing.Optional[str]
            endpoint_id filter

        status : typing.Optional[str]
            status filter

        attempted_at : typing.Optional[GetWorkspacesWsIdAttemptsRequestAttemptedAt]
            attempted_at filter (unix time in milliseconds).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetWorkspacesWsIdAttemptsResponseOne]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/attempts",
            method="GET",
            params={
                "page_no": page_no,
                "page_size": page_size,
                "limit": limit,
                "sort": sort,
                "after": after,
                "before": before,
                "created_at": convert_and_respect_annotation_metadata(
                    object_=created_at, annotation=GetWorkspacesWsIdAttemptsRequestCreatedAt, direction="write"
                ),
                "event_id": event_id,
                "endpoint_id": endpoint_id,
                "status": status,
                "attempted_at": convert_and_respect_annotation_metadata(
                    object_=attempted_at, annotation=GetWorkspacesWsIdAttemptsRequestAttemptedAt, direction="write"
                ),
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetWorkspacesWsIdAttemptsResponseOne,
                    parse_obj_as(
                        type_=GetWorkspacesWsIdAttemptsResponseOne,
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

    async def retrieve_a_webhook_attempt(
        self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Attempt]:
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
        AsyncHttpResponse[Attempt]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/attempts/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Attempt,
                    parse_obj_as(
                        type_=Attempt,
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
