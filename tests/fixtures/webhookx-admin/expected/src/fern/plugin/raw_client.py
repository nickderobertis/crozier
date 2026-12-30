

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
from ..types.get_workspaces_ws_id_plugins_request_created_at import GetWorkspacesWsIdPluginsRequestCreatedAt
from ..types.metadata import Metadata
from ..types.plugin import Plugin
from .types.get_workspaces_ws_id_plugins_request_sort import GetWorkspacesWsIdPluginsRequestSort
from .types.get_workspaces_ws_id_plugins_response_one import GetWorkspacesWsIdPluginsResponseOne
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPluginClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_plugins(
        self,
        ws_id: str,
        *,
        page_no: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[GetWorkspacesWsIdPluginsRequestSort] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        created_at: typing.Optional[GetWorkspacesWsIdPluginsRequestCreatedAt] = None,
        metadata: typing.Optional[typing.Dict[str, str]] = None,
        endpoint_id: typing.Optional[str] = None,
        source_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetWorkspacesWsIdPluginsResponseOne]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        page_no : typing.Optional[int]

        page_size : typing.Optional[int]

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.

        sort : typing.Optional[GetWorkspacesWsIdPluginsRequestSort]
            Only id.asc and id.desc are supported.

        after : typing.Optional[str]
            A cursor for use in pagination.

        before : typing.Optional[str]
            A cursor for use in pagination.

        name : typing.Optional[str]
            name filter

        enabled : typing.Optional[bool]
            enabled filter

        created_at : typing.Optional[GetWorkspacesWsIdPluginsRequestCreatedAt]
            created_at filter (unix time in milliseconds).

        metadata : typing.Optional[typing.Dict[str, str]]


        endpoint_id : typing.Optional[str]
            endpoint_id filter

        source_id : typing.Optional[str]
            source_id filter

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetWorkspacesWsIdPluginsResponseOne]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/plugins",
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
                    object_=created_at, annotation=GetWorkspacesWsIdPluginsRequestCreatedAt, direction="write"
                ),
                "metadata": metadata,
                "endpoint_id": endpoint_id,
                "source_id": source_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetWorkspacesWsIdPluginsResponseOne,
                    parse_obj_as(
                        type_=GetWorkspacesWsIdPluginsResponseOne,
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

    def create_a_plugin(
        self,
        ws_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        endpoint_id: typing.Optional[str] = OMIT,
        source_id: typing.Optional[str] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Plugin]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id : typing.Optional[str]

        name : typing.Optional[str]

        enabled : typing.Optional[bool]

        endpoint_id : typing.Optional[str]

        source_id : typing.Optional[str]

        config : typing.Optional[typing.Dict[str, typing.Any]]

        metadata : typing.Optional[Metadata]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Plugin]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/plugins",
            method="POST",
            json={
                "id": id,
                "name": name,
                "enabled": enabled,
                "endpoint_id": endpoint_id,
                "source_id": source_id,
                "config": config,
                "metadata": metadata,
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
                    Plugin,
                    parse_obj_as(
                        type_=Plugin,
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

    def retrieve_a_plugin(
        self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Plugin]:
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
        HttpResponse[Plugin]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/plugins/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Plugin,
                    parse_obj_as(
                        type_=Plugin,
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

    def update_a_plugin(
        self,
        ws_id: str,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        endpoint_id: typing.Optional[str] = OMIT,
        source_id: typing.Optional[str] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Plugin]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id_ : str

        id : typing.Optional[str]

        name : typing.Optional[str]

        enabled : typing.Optional[bool]

        endpoint_id : typing.Optional[str]

        source_id : typing.Optional[str]

        config : typing.Optional[typing.Dict[str, typing.Any]]

        metadata : typing.Optional[Metadata]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Plugin]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/plugins/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "enabled": enabled,
                "endpoint_id": endpoint_id,
                "source_id": source_id,
                "config": config,
                "metadata": metadata,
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
                    Plugin,
                    parse_obj_as(
                        type_=Plugin,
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

    def delete_a_plugin(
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
            f"workspaces/{encode_path_param(ws_id)}/plugins/{encode_path_param(id)}",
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


class AsyncRawPluginClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_plugins(
        self,
        ws_id: str,
        *,
        page_no: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[GetWorkspacesWsIdPluginsRequestSort] = None,
        after: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        enabled: typing.Optional[bool] = None,
        created_at: typing.Optional[GetWorkspacesWsIdPluginsRequestCreatedAt] = None,
        metadata: typing.Optional[typing.Dict[str, str]] = None,
        endpoint_id: typing.Optional[str] = None,
        source_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetWorkspacesWsIdPluginsResponseOne]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        page_no : typing.Optional[int]

        page_size : typing.Optional[int]

        limit : typing.Optional[int]
            A limit on the number of objects to be returned. Limit can range between 1 and 1000, and the default is 20.

        sort : typing.Optional[GetWorkspacesWsIdPluginsRequestSort]
            Only id.asc and id.desc are supported.

        after : typing.Optional[str]
            A cursor for use in pagination.

        before : typing.Optional[str]
            A cursor for use in pagination.

        name : typing.Optional[str]
            name filter

        enabled : typing.Optional[bool]
            enabled filter

        created_at : typing.Optional[GetWorkspacesWsIdPluginsRequestCreatedAt]
            created_at filter (unix time in milliseconds).

        metadata : typing.Optional[typing.Dict[str, str]]


        endpoint_id : typing.Optional[str]
            endpoint_id filter

        source_id : typing.Optional[str]
            source_id filter

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetWorkspacesWsIdPluginsResponseOne]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/plugins",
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
                    object_=created_at, annotation=GetWorkspacesWsIdPluginsRequestCreatedAt, direction="write"
                ),
                "metadata": metadata,
                "endpoint_id": endpoint_id,
                "source_id": source_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetWorkspacesWsIdPluginsResponseOne,
                    parse_obj_as(
                        type_=GetWorkspacesWsIdPluginsResponseOne,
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

    async def create_a_plugin(
        self,
        ws_id: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        endpoint_id: typing.Optional[str] = OMIT,
        source_id: typing.Optional[str] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Plugin]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id : typing.Optional[str]

        name : typing.Optional[str]

        enabled : typing.Optional[bool]

        endpoint_id : typing.Optional[str]

        source_id : typing.Optional[str]

        config : typing.Optional[typing.Dict[str, typing.Any]]

        metadata : typing.Optional[Metadata]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Plugin]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/plugins",
            method="POST",
            json={
                "id": id,
                "name": name,
                "enabled": enabled,
                "endpoint_id": endpoint_id,
                "source_id": source_id,
                "config": config,
                "metadata": metadata,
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
                    Plugin,
                    parse_obj_as(
                        type_=Plugin,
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

    async def retrieve_a_plugin(
        self, ws_id: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Plugin]:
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
        AsyncHttpResponse[Plugin]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/plugins/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Plugin,
                    parse_obj_as(
                        type_=Plugin,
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

    async def update_a_plugin(
        self,
        ws_id: str,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        endpoint_id: typing.Optional[str] = OMIT,
        source_id: typing.Optional[str] = OMIT,
        config: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        metadata: typing.Optional[Metadata] = OMIT,
        created_at: typing.Optional[int] = OMIT,
        updated_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Plugin]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        id_ : str

        id : typing.Optional[str]

        name : typing.Optional[str]

        enabled : typing.Optional[bool]

        endpoint_id : typing.Optional[str]

        source_id : typing.Optional[str]

        config : typing.Optional[typing.Dict[str, typing.Any]]

        metadata : typing.Optional[Metadata]

        created_at : typing.Optional[int]

        updated_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Plugin]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/plugins/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "name": name,
                "enabled": enabled,
                "endpoint_id": endpoint_id,
                "source_id": source_id,
                "config": config,
                "metadata": metadata,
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
                    Plugin,
                    parse_obj_as(
                        type_=Plugin,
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

    async def delete_a_plugin(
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
            f"workspaces/{encode_path_param(ws_id)}/plugins/{encode_path_param(id)}",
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
