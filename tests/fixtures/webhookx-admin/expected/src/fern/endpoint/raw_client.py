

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
from ..types.endpoint import Endpoint
from ..types.endpoint_request import EndpointRequest
from ..types.endpoint_retry import EndpointRetry
from ..types.get_workspaces_ws_id_endpoints_request_created_at import GetWorkspacesWsIdEndpointsRequestCreatedAt
from ..types.metadata import Metadata
from ..types.rate_limit import RateLimit
from .types.get_workspaces_ws_id_endpoints_request_sort import GetWorkspacesWsIdEndpointsRequestSort
from .types.get_workspaces_ws_id_endpoints_response_one import GetWorkspacesWsIdEndpointsResponseOne
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawEndpointClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_endpoints(
        self,
        ws_id: str,
        *,
        page_no: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[GetWorkspacesWsIdEndpointsRequestSort] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        created_at: typing.Optional[GetWorkspacesWsIdEndpointsRequestCreatedAt] = None,
        metadata: typing.Optional[typing.Dict[str, str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetWorkspacesWsIdEndpointsResponseOne]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        page_no : typing.Optional[int]

        page_size : typing.Optional[int]

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.

        sort : typing.Optional[GetWorkspacesWsIdEndpointsRequestSort]
            Only id.asc and id.desc are supported.

        after : typing.Optional[str]
            A cursor for use in pagination.

        before : typing.Optional[str]
            A cursor for use in pagination.

        name : typing.Optional[str]
            name filter

        enabled : typing.Optional[bool]
            enabled filter

        created_at : typing.Optional[GetWorkspacesWsIdEndpointsRequestCreatedAt]
            created_at filter (unix time in milliseconds).

        metadata : typing.Optional[typing.Dict[str, str]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetWorkspacesWsIdEndpointsResponseOne]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/endpoints",
            method="GET",
            params={
                "page_no": page_no,
                "page_size": page_size,
                "limit": limit,
                "sort": sort,
                "after": after,
                "before": before,
                "name": name,
                "enabled": enabled,
                "created_at": convert_and_respect_annotation_metadata(
                    object_=created_at, annotation=GetWorkspacesWsIdEndpointsRequestCreatedAt, direction="write"
                ),
                "metadata": metadata,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetWorkspacesWsIdEndpointsResponseOne,
                    parse_obj_as(
                        type_=GetWorkspacesWsIdEndpointsResponseOne,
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

    def create_a_endpoint(
        self,
        ws_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        request: typing.Optional[EndpointRequest] = OMIT,
        retry: typing.Optional[EndpointRetry] = OMIT,
        events: typing.Optional[typing.Sequence[str]] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        rate_limit: typing.Optional[RateLimit] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Endpoint]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        enabled : typing.Optional[bool]

        request : typing.Optional[EndpointRequest]

        retry : typing.Optional[EndpointRetry]

        events : typing.Optional[typing.Sequence[str]]

        metadata : typing.Optional[Metadata]

        rate_limit : typing.Optional[RateLimit]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Endpoint]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/endpoints",
            method="POST",
            json={
                "id": id,
                "name": name,
                "description": description,
                "enabled": enabled,
                "request": convert_and_respect_annotation_metadata(
                    object_=request, annotation=EndpointRequest, direction="write"
                ),
                "retry": convert_and_respect_annotation_metadata(
                    object_=retry, annotation=EndpointRetry, direction="write"
                ),
                "events": events,
                "metadata": metadata,
                "rate_limit": convert_and_respect_annotation_metadata(
                    object_=rate_limit, annotation=typing.Optional[RateLimit], direction="write"
                ),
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
                    Endpoint,
                    parse_obj_as(
                        type_=Endpoint,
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

    def retrieve_a_endpoint(
        self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Endpoint]:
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
        HttpResponse[Endpoint]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/endpoints/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Endpoint,
                    parse_obj_as(
                        type_=Endpoint,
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

    def update_a_endpoint(
        self,
        ws_id: str,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        request: typing.Optional[EndpointRequest] = OMIT,
        retry: typing.Optional[EndpointRetry] = OMIT,
        events: typing.Optional[typing.Sequence[str]] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        rate_limit: typing.Optional[RateLimit] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Endpoint]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id_ : str

        id : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        enabled : typing.Optional[bool]

        request : typing.Optional[EndpointRequest]

        retry : typing.Optional[EndpointRetry]

        events : typing.Optional[typing.Sequence[str]]

        metadata : typing.Optional[Metadata]

        rate_limit : typing.Optional[RateLimit]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Endpoint]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/endpoints/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "description": description,
                "enabled": enabled,
                "request": convert_and_respect_annotation_metadata(
                    object_=request, annotation=EndpointRequest, direction="write"
                ),
                "retry": convert_and_respect_annotation_metadata(
                    object_=retry, annotation=EndpointRetry, direction="write"
                ),
                "events": events,
                "metadata": metadata,
                "rate_limit": convert_and_respect_annotation_metadata(
                    object_=rate_limit, annotation=typing.Optional[RateLimit], direction="write"
                ),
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
                    Endpoint,
                    parse_obj_as(
                        type_=Endpoint,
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

    def delete_a_endpoint(
        self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/endpoints/{encode_path_param(id)}",
            method="DELETE",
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


class AsyncRawEndpointClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_endpoints(
        self,
        ws_id: str,
        *,
        page_no: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[GetWorkspacesWsIdEndpointsRequestSort] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        created_at: typing.Optional[GetWorkspacesWsIdEndpointsRequestCreatedAt] = None,
        metadata: typing.Optional[typing.Dict[str, str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetWorkspacesWsIdEndpointsResponseOne]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        page_no : typing.Optional[int]

        page_size : typing.Optional[int]

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.

        sort : typing.Optional[GetWorkspacesWsIdEndpointsRequestSort]
            Only id.asc and id.desc are supported.

        after : typing.Optional[str]
            A cursor for use in pagination.

        before : typing.Optional[str]
            A cursor for use in pagination.

        name : typing.Optional[str]
            name filter

        enabled : typing.Optional[bool]
            enabled filter

        created_at : typing.Optional[GetWorkspacesWsIdEndpointsRequestCreatedAt]
            created_at filter (unix time in milliseconds).

        metadata : typing.Optional[typing.Dict[str, str]]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetWorkspacesWsIdEndpointsResponseOne]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/endpoints",
            method="GET",
            params={
                "page_no": page_no,
                "page_size": page_size,
                "limit": limit,
                "sort": sort,
                "after": after,
                "before": before,
                "name": name,
                "enabled": enabled,
                "created_at": convert_and_respect_annotation_metadata(
                    object_=created_at, annotation=GetWorkspacesWsIdEndpointsRequestCreatedAt, direction="write"
                ),
                "metadata": metadata,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetWorkspacesWsIdEndpointsResponseOne,
                    parse_obj_as(
                        type_=GetWorkspacesWsIdEndpointsResponseOne,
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

    async def create_a_endpoint(
        self,
        ws_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        request: typing.Optional[EndpointRequest] = OMIT,
        retry: typing.Optional[EndpointRetry] = OMIT,
        events: typing.Optional[typing.Sequence[str]] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        rate_limit: typing.Optional[RateLimit] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Endpoint]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        enabled : typing.Optional[bool]

        request : typing.Optional[EndpointRequest]

        retry : typing.Optional[EndpointRetry]

        events : typing.Optional[typing.Sequence[str]]

        metadata : typing.Optional[Metadata]

        rate_limit : typing.Optional[RateLimit]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Endpoint]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/endpoints",
            method="POST",
            json={
                "id": id,
                "name": name,
                "description": description,
                "enabled": enabled,
                "request": convert_and_respect_annotation_metadata(
                    object_=request, annotation=EndpointRequest, direction="write"
                ),
                "retry": convert_and_respect_annotation_metadata(
                    object_=retry, annotation=EndpointRetry, direction="write"
                ),
                "events": events,
                "metadata": metadata,
                "rate_limit": convert_and_respect_annotation_metadata(
                    object_=rate_limit, annotation=typing.Optional[RateLimit], direction="write"
                ),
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
                    Endpoint,
                    parse_obj_as(
                        type_=Endpoint,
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

    async def retrieve_a_endpoint(
        self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Endpoint]:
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
        AsyncHttpResponse[Endpoint]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/endpoints/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Endpoint,
                    parse_obj_as(
                        type_=Endpoint,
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

    async def update_a_endpoint(
        self,
        ws_id: str,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        request: typing.Optional[EndpointRequest] = OMIT,
        retry: typing.Optional[EndpointRetry] = OMIT,
        events: typing.Optional[typing.Sequence[str]] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        rate_limit: typing.Optional[RateLimit] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Endpoint]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id_ : str

        id : typing.Optional[str]

        name : typing.Optional[str]

        description : typing.Optional[str]

        enabled : typing.Optional[bool]

        request : typing.Optional[EndpointRequest]

        retry : typing.Optional[EndpointRetry]

        events : typing.Optional[typing.Sequence[str]]

        metadata : typing.Optional[Metadata]

        rate_limit : typing.Optional[RateLimit]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Endpoint]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/endpoints/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "description": description,
                "enabled": enabled,
                "request": convert_and_respect_annotation_metadata(
                    object_=request, annotation=EndpointRequest, direction="write"
                ),
                "retry": convert_and_respect_annotation_metadata(
                    object_=retry, annotation=EndpointRetry, direction="write"
                ),
                "events": events,
                "metadata": metadata,
                "rate_limit": convert_and_respect_annotation_metadata(
                    object_=rate_limit, annotation=typing.Optional[RateLimit], direction="write"
                ),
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
                    Endpoint,
                    parse_obj_as(
                        type_=Endpoint,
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

    async def delete_a_endpoint(
        self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/endpoints/{encode_path_param(id)}",
            method="DELETE",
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
