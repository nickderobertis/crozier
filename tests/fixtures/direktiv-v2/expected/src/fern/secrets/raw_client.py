

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from .types.get_api_v2namespaces_namespace_secrets_response import GetApiV2NamespacesNamespaceSecretsResponse
from .types.get_api_v2namespaces_namespace_secrets_secret_name_response import (
    GetApiV2NamespacesNamespaceSecretsSecretNameResponse,
)
from .types.patch_api_v2namespaces_namespace_secrets_secret_name_response import (
    PatchApiV2NamespacesNamespaceSecretsSecretNameResponse,
)
from .types.post_api_v2namespaces_namespace_secrets_response import PostApiV2NamespacesNamespaceSecretsResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSecretsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def gets_all_direktiv_secrets_in_a_namespace(
        self, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetApiV2NamespacesNamespaceSecretsResponse]:
        """
        Parameters
        ----------
        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetApiV2NamespacesNamespaceSecretsResponse]
            list of direktiv secrets
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/secrets",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2NamespacesNamespaceSecretsResponse,
                    parse_obj_as(
                        type_=GetApiV2NamespacesNamespaceSecretsResponse,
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

    def creates_a_new_direktiv_secret(
        self,
        namespace: str,
        *,
        name: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostApiV2NamespacesNamespaceSecretsResponse]:
        """
        Parameters
        ----------
        namespace : str

        name : typing.Optional[str]
            a unique name string of the secret

        data : typing.Optional[str]
            base64 encoded string of the secret's data

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostApiV2NamespacesNamespaceSecretsResponse]
            data of the created direktiv secret
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/secrets",
            method="POST",
            json={
                "name": name,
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
                    PostApiV2NamespacesNamespaceSecretsResponse,
                    parse_obj_as(
                        type_=PostApiV2NamespacesNamespaceSecretsResponse,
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

    def fetches_a_direktiv_secret(
        self, namespace: str, secret_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetApiV2NamespacesNamespaceSecretsSecretNameResponse]:
        """
        Parameters
        ----------
        namespace : str

        secret_name : str
            name of the secret

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetApiV2NamespacesNamespaceSecretsSecretNameResponse]
            data of the direktiv  secret
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/secrets/{encode_path_param(secret_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2NamespacesNamespaceSecretsSecretNameResponse,
                    parse_obj_as(
                        type_=GetApiV2NamespacesNamespaceSecretsSecretNameResponse,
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

    def removes_a_direktiv_secret(
        self, namespace: str, secret_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        namespace : str

        secret_name : str
            name of the secret

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/secrets/{encode_path_param(secret_name)}",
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

    def updates_a_direktiv_secret(
        self,
        namespace: str,
        secret_name: str,
        *,
        name: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PatchApiV2NamespacesNamespaceSecretsSecretNameResponse]:
        """
        Parameters
        ----------
        namespace : str

        secret_name : str
            name of the secret

        name : typing.Optional[str]
            a unique name string of the secret

        data : typing.Optional[str]
            base64 encoded string of the secret's data

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PatchApiV2NamespacesNamespaceSecretsSecretNameResponse]
            data of the updated direktiv secret
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/secrets/{encode_path_param(secret_name)}",
            method="PATCH",
            json={
                "name": name,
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
                    PatchApiV2NamespacesNamespaceSecretsSecretNameResponse,
                    parse_obj_as(
                        type_=PatchApiV2NamespacesNamespaceSecretsSecretNameResponse,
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


class AsyncRawSecretsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def gets_all_direktiv_secrets_in_a_namespace(
        self, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetApiV2NamespacesNamespaceSecretsResponse]:
        """
        Parameters
        ----------
        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetApiV2NamespacesNamespaceSecretsResponse]
            list of direktiv secrets
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/secrets",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2NamespacesNamespaceSecretsResponse,
                    parse_obj_as(
                        type_=GetApiV2NamespacesNamespaceSecretsResponse,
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

    async def creates_a_new_direktiv_secret(
        self,
        namespace: str,
        *,
        name: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostApiV2NamespacesNamespaceSecretsResponse]:
        """
        Parameters
        ----------
        namespace : str

        name : typing.Optional[str]
            a unique name string of the secret

        data : typing.Optional[str]
            base64 encoded string of the secret's data

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostApiV2NamespacesNamespaceSecretsResponse]
            data of the created direktiv secret
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/secrets",
            method="POST",
            json={
                "name": name,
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
                    PostApiV2NamespacesNamespaceSecretsResponse,
                    parse_obj_as(
                        type_=PostApiV2NamespacesNamespaceSecretsResponse,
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

    async def fetches_a_direktiv_secret(
        self, namespace: str, secret_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetApiV2NamespacesNamespaceSecretsSecretNameResponse]:
        """
        Parameters
        ----------
        namespace : str

        secret_name : str
            name of the secret

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetApiV2NamespacesNamespaceSecretsSecretNameResponse]
            data of the direktiv  secret
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/secrets/{encode_path_param(secret_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2NamespacesNamespaceSecretsSecretNameResponse,
                    parse_obj_as(
                        type_=GetApiV2NamespacesNamespaceSecretsSecretNameResponse,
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

    async def removes_a_direktiv_secret(
        self, namespace: str, secret_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        namespace : str

        secret_name : str
            name of the secret

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/secrets/{encode_path_param(secret_name)}",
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

    async def updates_a_direktiv_secret(
        self,
        namespace: str,
        secret_name: str,
        *,
        name: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PatchApiV2NamespacesNamespaceSecretsSecretNameResponse]:
        """
        Parameters
        ----------
        namespace : str

        secret_name : str
            name of the secret

        name : typing.Optional[str]
            a unique name string of the secret

        data : typing.Optional[str]
            base64 encoded string of the secret's data

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PatchApiV2NamespacesNamespaceSecretsSecretNameResponse]
            data of the updated direktiv secret
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/secrets/{encode_path_param(secret_name)}",
            method="PATCH",
            json={
                "name": name,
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
                    PatchApiV2NamespacesNamespaceSecretsSecretNameResponse,
                    parse_obj_as(
                        type_=PatchApiV2NamespacesNamespaceSecretsSecretNameResponse,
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
