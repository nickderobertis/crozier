

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from .types.get_api_v2namespaces_namespace_variables_response import GetApiV2NamespacesNamespaceVariablesResponse
from .types.get_api_v2namespaces_namespace_variables_variable_id_response import (
    GetApiV2NamespacesNamespaceVariablesVariableIdResponse,
)
from .types.patch_api_v2namespaces_namespace_variables_variable_id_response import (
    PatchApiV2NamespacesNamespaceVariablesVariableIdResponse,
)
from .types.post_api_v2namespaces_namespace_variables_response import PostApiV2NamespacesNamespaceVariablesResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawVariablesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def gets_all_direktiv_variables_in_a_namespace(
        self,
        namespace: str,
        *,
        workflow_path: typing.Optional[str] = None,
        instance_id: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetApiV2NamespacesNamespaceVariablesResponse]:
        """
        Parameters
        ----------
        namespace : str

        workflow_path : typing.Optional[str]
            When set, the list will contain all variables under this workflow path

        instance_id : typing.Optional[str]
            When set, the list will contain all variables under this instance id

        name : typing.Optional[str]
            When set, the list will contain only variables having this name. Empty list return when the filter matches to no variable

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetApiV2NamespacesNamespaceVariablesResponse]
            list of direktiv variables
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/variables",
            method="GET",
            params={
                "workflowPath": workflow_path,
                "instanceId": instance_id,
                "name": name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2NamespacesNamespaceVariablesResponse,
                    parse_obj_as(
                        type_=GetApiV2NamespacesNamespaceVariablesResponse,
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

    def creates_a_new_direktiv_variable(
        self,
        namespace: str,
        *,
        name: typing.Optional[str] = OMIT,
        mime_type: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        workflow_path: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostApiV2NamespacesNamespaceVariablesResponse]:
        """
        Parameters
        ----------
        namespace : str

        name : typing.Optional[str]
            a unique name string of the variable (unique within the referenced object)

        mime_type : typing.Optional[str]
            mime type of the variable's data

        data : typing.Optional[str]
            base64 encoded string of the variable's data

        workflow_path : typing.Optional[str]
            (only when linking to a workflow) path string to a workflow file

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostApiV2NamespacesNamespaceVariablesResponse]
            data of the created direktiv variable
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/variables",
            method="POST",
            json={
                "name": name,
                "mimeType": mime_type,
                "data": data,
                "workflowPath": workflow_path,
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
                    PostApiV2NamespacesNamespaceVariablesResponse,
                    parse_obj_as(
                        type_=PostApiV2NamespacesNamespaceVariablesResponse,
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

    def removes_multiple_direktiv_variables(
        self,
        namespace: str,
        *,
        ids: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        namespace : str

        ids : typing.Optional[str]
            Comma separated string of variables ids

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/variables",
            method="DELETE",
            params={
                "ids": ids,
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

    def fetches_a_direktiv_variable(
        self, namespace: str, variable_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetApiV2NamespacesNamespaceVariablesVariableIdResponse]:
        """
        Parameters
        ----------
        namespace : str

        variable_id : str
            id string of the variable

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetApiV2NamespacesNamespaceVariablesVariableIdResponse]
            data of the direktiv  variable
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/variables/{encode_path_param(variable_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2NamespacesNamespaceVariablesVariableIdResponse,
                    parse_obj_as(
                        type_=GetApiV2NamespacesNamespaceVariablesVariableIdResponse,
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

    def removes_a_direktiv_variable(
        self, namespace: str, variable_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        namespace : str

        variable_id : str
            id string of the variable

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/variables/{encode_path_param(variable_id)}",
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

    def updates_a_direktiv_variable(
        self,
        namespace: str,
        variable_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        mime_type: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PatchApiV2NamespacesNamespaceVariablesVariableIdResponse]:
        """
        Parameters
        ----------
        namespace : str

        variable_id : str
            id string of the variable

        name : typing.Optional[str]
            a unique name string of the variable (unique within the referenced object)

        mime_type : typing.Optional[str]
            mime type of the variable's data

        data : typing.Optional[str]
            base64 encoded string of the variable's data

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PatchApiV2NamespacesNamespaceVariablesVariableIdResponse]
            data of the updated direktiv variable
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/variables/{encode_path_param(variable_id)}",
            method="PATCH",
            json={
                "name": name,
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
                    PatchApiV2NamespacesNamespaceVariablesVariableIdResponse,
                    parse_obj_as(
                        type_=PatchApiV2NamespacesNamespaceVariablesVariableIdResponse,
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


class AsyncRawVariablesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def gets_all_direktiv_variables_in_a_namespace(
        self,
        namespace: str,
        *,
        workflow_path: typing.Optional[str] = None,
        instance_id: typing.Optional[str] = None,
        name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetApiV2NamespacesNamespaceVariablesResponse]:
        """
        Parameters
        ----------
        namespace : str

        workflow_path : typing.Optional[str]
            When set, the list will contain all variables under this workflow path

        instance_id : typing.Optional[str]
            When set, the list will contain all variables under this instance id

        name : typing.Optional[str]
            When set, the list will contain only variables having this name. Empty list return when the filter matches to no variable

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetApiV2NamespacesNamespaceVariablesResponse]
            list of direktiv variables
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/variables",
            method="GET",
            params={
                "workflowPath": workflow_path,
                "instanceId": instance_id,
                "name": name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2NamespacesNamespaceVariablesResponse,
                    parse_obj_as(
                        type_=GetApiV2NamespacesNamespaceVariablesResponse,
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

    async def creates_a_new_direktiv_variable(
        self,
        namespace: str,
        *,
        name: typing.Optional[str] = OMIT,
        mime_type: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        workflow_path: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostApiV2NamespacesNamespaceVariablesResponse]:
        """
        Parameters
        ----------
        namespace : str

        name : typing.Optional[str]
            a unique name string of the variable (unique within the referenced object)

        mime_type : typing.Optional[str]
            mime type of the variable's data

        data : typing.Optional[str]
            base64 encoded string of the variable's data

        workflow_path : typing.Optional[str]
            (only when linking to a workflow) path string to a workflow file

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostApiV2NamespacesNamespaceVariablesResponse]
            data of the created direktiv variable
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/variables",
            method="POST",
            json={
                "name": name,
                "mimeType": mime_type,
                "data": data,
                "workflowPath": workflow_path,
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
                    PostApiV2NamespacesNamespaceVariablesResponse,
                    parse_obj_as(
                        type_=PostApiV2NamespacesNamespaceVariablesResponse,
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

    async def removes_multiple_direktiv_variables(
        self,
        namespace: str,
        *,
        ids: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        namespace : str

        ids : typing.Optional[str]
            Comma separated string of variables ids

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/variables",
            method="DELETE",
            params={
                "ids": ids,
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

    async def fetches_a_direktiv_variable(
        self, namespace: str, variable_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetApiV2NamespacesNamespaceVariablesVariableIdResponse]:
        """
        Parameters
        ----------
        namespace : str

        variable_id : str
            id string of the variable

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetApiV2NamespacesNamespaceVariablesVariableIdResponse]
            data of the direktiv  variable
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/variables/{encode_path_param(variable_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2NamespacesNamespaceVariablesVariableIdResponse,
                    parse_obj_as(
                        type_=GetApiV2NamespacesNamespaceVariablesVariableIdResponse,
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

    async def removes_a_direktiv_variable(
        self, namespace: str, variable_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        namespace : str

        variable_id : str
            id string of the variable

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/variables/{encode_path_param(variable_id)}",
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

    async def updates_a_direktiv_variable(
        self,
        namespace: str,
        variable_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        mime_type: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PatchApiV2NamespacesNamespaceVariablesVariableIdResponse]:
        """
        Parameters
        ----------
        namespace : str

        variable_id : str
            id string of the variable

        name : typing.Optional[str]
            a unique name string of the variable (unique within the referenced object)

        mime_type : typing.Optional[str]
            mime type of the variable's data

        data : typing.Optional[str]
            base64 encoded string of the variable's data

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PatchApiV2NamespacesNamespaceVariablesVariableIdResponse]
            data of the updated direktiv variable
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/variables/{encode_path_param(variable_id)}",
            method="PATCH",
            json={
                "name": name,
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
                    PatchApiV2NamespacesNamespaceVariablesVariableIdResponse,
                    parse_obj_as(
                        type_=PatchApiV2NamespacesNamespaceVariablesVariableIdResponse,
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
