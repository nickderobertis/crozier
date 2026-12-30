

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from .types.get_api_v2namespaces_namespace_registries_response import GetApiV2NamespacesNamespaceRegistriesResponse
from .types.post_api_v2namespaces_namespace_registries_response import PostApiV2NamespacesNamespaceRegistriesResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawRegistriesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_namespace_registries(
        self, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetApiV2NamespacesNamespaceRegistriesResponse]:
        """
        Parameters
        ----------
        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetApiV2NamespacesNamespaceRegistriesResponse]
            Registries list returned
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/registries",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2NamespacesNamespaceRegistriesResponse,
                    parse_obj_as(
                        type_=GetApiV2NamespacesNamespaceRegistriesResponse,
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

    def create_a_new_registry_secret(
        self,
        namespace: str,
        *,
        url: typing.Optional[str] = OMIT,
        user: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostApiV2NamespacesNamespaceRegistriesResponse]:
        """
        Parameters
        ----------
        namespace : str

        url : typing.Optional[str]
            url of the registry

        user : typing.Optional[str]
            username of the registry

        password : typing.Optional[str]
            password string

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostApiV2NamespacesNamespaceRegistriesResponse]
            Created registry object returned
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/registries",
            method="POST",
            json={
                "url": url,
                "user": user,
                "password": password,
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
                    PostApiV2NamespacesNamespaceRegistriesResponse,
                    parse_obj_as(
                        type_=PostApiV2NamespacesNamespaceRegistriesResponse,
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

    def remove_a_registry_secret(
        self, namespace: str, registry_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        namespace : str

        registry_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/registries/{encode_path_param(registry_id)}",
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


class AsyncRawRegistriesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_namespace_registries(
        self, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetApiV2NamespacesNamespaceRegistriesResponse]:
        """
        Parameters
        ----------
        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetApiV2NamespacesNamespaceRegistriesResponse]
            Registries list returned
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/registries",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2NamespacesNamespaceRegistriesResponse,
                    parse_obj_as(
                        type_=GetApiV2NamespacesNamespaceRegistriesResponse,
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

    async def create_a_new_registry_secret(
        self,
        namespace: str,
        *,
        url: typing.Optional[str] = OMIT,
        user: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostApiV2NamespacesNamespaceRegistriesResponse]:
        """
        Parameters
        ----------
        namespace : str

        url : typing.Optional[str]
            url of the registry

        user : typing.Optional[str]
            username of the registry

        password : typing.Optional[str]
            password string

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostApiV2NamespacesNamespaceRegistriesResponse]
            Created registry object returned
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/registries",
            method="POST",
            json={
                "url": url,
                "user": user,
                "password": password,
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
                    PostApiV2NamespacesNamespaceRegistriesResponse,
                    parse_obj_as(
                        type_=PostApiV2NamespacesNamespaceRegistriesResponse,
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

    async def remove_a_registry_secret(
        self, namespace: str, registry_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        namespace : str

        registry_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/registries/{encode_path_param(registry_id)}",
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
