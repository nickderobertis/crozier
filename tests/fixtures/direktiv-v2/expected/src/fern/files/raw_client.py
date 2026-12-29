

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from .types.get_api_v2namespaces_namespace_files_path_response import GetApiV2NamespacesNamespaceFilesPathResponse
from .types.patch_api_v2namespaces_namespace_files_path_response import PatchApiV2NamespacesNamespaceFilesPathResponse
from .types.post_api_v2namespaces_namespace_files_path_request_type import (
    PostApiV2NamespacesNamespaceFilesPathRequestType,
)
from .types.post_api_v2namespaces_namespace_files_path_response import PostApiV2NamespacesNamespaceFilesPathResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFilesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def read_any_node_in_the_filesystem_tree(
        self, namespace: str, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetApiV2NamespacesNamespaceFilesPathResponse]:
        """
        Parameters
        ----------
        namespace : str

        path : str
            path of the node to read (with slashes)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetApiV2NamespacesNamespaceFilesPathResponse]
            filesystem tree node data
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/files/{encode_path_param(path)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2NamespacesNamespaceFilesPathResponse,
                    parse_obj_as(
                        type_=GetApiV2NamespacesNamespaceFilesPathResponse,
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

    def create_a_node_in_the_filesystem_tree(
        self,
        namespace: str,
        path: str,
        *,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[PostApiV2NamespacesNamespaceFilesPathRequestType] = OMIT,
        mime_type: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostApiV2NamespacesNamespaceFilesPathResponse]:
        """
        Parameters
        ----------
        namespace : str

        path : str
            path of the parent node (with slashes)

        name : typing.Optional[str]
            name of the node(file or directory name)

        type : typing.Optional[PostApiV2NamespacesNamespaceFilesPathRequestType]
            type of the node

        mime_type : typing.Optional[str]
            (only with type != directory) mime type of the file content

        data : typing.Optional[str]
            (only with type != directory) base64 encoded string of the file content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostApiV2NamespacesNamespaceFilesPathResponse]
            filesystem tree node created successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/files/{encode_path_param(path)}",
            method="POST",
            json={
                "name": name,
                "type": type,
                "mimeType": mime_type,
                "data": data,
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
                    PostApiV2NamespacesNamespaceFilesPathResponse,
                    parse_obj_as(
                        type_=PostApiV2NamespacesNamespaceFilesPathResponse,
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

    def delete_any_node_in_the_filesystem_tree(
        self, namespace: str, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        namespace : str

        path : str
            path of the node to delete (with slashes)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/files/{encode_path_param(path)}",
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

    def update_a_node_in_the_filesystem_tree_change_path_or_data(
        self,
        namespace: str,
        path_path_param: str,
        *,
        path: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PatchApiV2NamespacesNamespaceFilesPathResponse]:
        """
        Parameters
        ----------
        namespace : str

        path_path_param : str
            path of the parent node (with slashes)

        path : typing.Optional[str]
            the new absolute path of the node(file or directory name)

        data : typing.Optional[str]
            (only with type != directory) base64 encoded string of the file content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PatchApiV2NamespacesNamespaceFilesPathResponse]
            filesystem tree node updated successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/files/{encode_path_param(path_path_param)}",
            method="PATCH",
            json={
                "path": path,
                "data": data,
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
                    PatchApiV2NamespacesNamespaceFilesPathResponse,
                    parse_obj_as(
                        type_=PatchApiV2NamespacesNamespaceFilesPathResponse,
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


class AsyncRawFilesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def read_any_node_in_the_filesystem_tree(
        self, namespace: str, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetApiV2NamespacesNamespaceFilesPathResponse]:
        """
        Parameters
        ----------
        namespace : str

        path : str
            path of the node to read (with slashes)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetApiV2NamespacesNamespaceFilesPathResponse]
            filesystem tree node data
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/files/{encode_path_param(path)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2NamespacesNamespaceFilesPathResponse,
                    parse_obj_as(
                        type_=GetApiV2NamespacesNamespaceFilesPathResponse,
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

    async def create_a_node_in_the_filesystem_tree(
        self,
        namespace: str,
        path: str,
        *,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[PostApiV2NamespacesNamespaceFilesPathRequestType] = OMIT,
        mime_type: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostApiV2NamespacesNamespaceFilesPathResponse]:
        """
        Parameters
        ----------
        namespace : str

        path : str
            path of the parent node (with slashes)

        name : typing.Optional[str]
            name of the node(file or directory name)

        type : typing.Optional[PostApiV2NamespacesNamespaceFilesPathRequestType]
            type of the node

        mime_type : typing.Optional[str]
            (only with type != directory) mime type of the file content

        data : typing.Optional[str]
            (only with type != directory) base64 encoded string of the file content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostApiV2NamespacesNamespaceFilesPathResponse]
            filesystem tree node created successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/files/{encode_path_param(path)}",
            method="POST",
            json={
                "name": name,
                "type": type,
                "mimeType": mime_type,
                "data": data,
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
                    PostApiV2NamespacesNamespaceFilesPathResponse,
                    parse_obj_as(
                        type_=PostApiV2NamespacesNamespaceFilesPathResponse,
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

    async def delete_any_node_in_the_filesystem_tree(
        self, namespace: str, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        namespace : str

        path : str
            path of the node to delete (with slashes)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/files/{encode_path_param(path)}",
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

    async def update_a_node_in_the_filesystem_tree_change_path_or_data(
        self,
        namespace: str,
        path_path_param: str,
        *,
        path: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PatchApiV2NamespacesNamespaceFilesPathResponse]:
        """
        Parameters
        ----------
        namespace : str

        path_path_param : str
            path of the parent node (with slashes)

        path : typing.Optional[str]
            the new absolute path of the node(file or directory name)

        data : typing.Optional[str]
            (only with type != directory) base64 encoded string of the file content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PatchApiV2NamespacesNamespaceFilesPathResponse]
            filesystem tree node updated successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/files/{encode_path_param(path_path_param)}",
            method="PATCH",
            json={
                "path": path,
                "data": data,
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
                    PatchApiV2NamespacesNamespaceFilesPathResponse,
                    parse_obj_as(
                        type_=PatchApiV2NamespacesNamespaceFilesPathResponse,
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
