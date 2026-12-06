

import typing
from json.decoder import JSONDecodeError

from .core.api_error import ApiError
from .core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from .core.http_response import AsyncHttpResponse, HttpResponse
from .core.jsonable_encoder import encode_path_param
from .core.parse_error import ParsingError
from .core.pydantic_utilities import parse_obj_as
from .core.request_options import RequestOptions
from .types.admin_api_key import AdminApiKey
from .types.admin_api_keys_delete_response import AdminApiKeysDeleteResponse
from .types.admin_api_keys_list_request_order import AdminApiKeysListRequestOrder
from .types.api_key_list import ApiKeyList
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFernApi:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def admin_api_keys_list(
        self,
        *,
        after: typing.Optional[str] = None,
        order: typing.Optional[AdminApiKeysListRequestOrder] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiKeyList]:
        """
        Retrieve a paginated list of organization admin API keys.

        Parameters
        ----------
        after : typing.Optional[str]
            Return keys with IDs that come after this ID in the pagination order.

        order : typing.Optional[AdminApiKeysListRequestOrder]
            Order results by creation time, ascending or descending.

        limit : typing.Optional[int]
            Maximum number of keys to return.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiKeyList]
            A list of organization API keys.
        """
        _response = self._client_wrapper.httpx_client.request(
            "organization/admin_api_keys",
            method="GET",
            params={
                "after": after,
                "order": order,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiKeyList,
                    parse_obj_as(
                        type_=ApiKeyList,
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

    def admin_api_keys_create(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AdminApiKey]:
        """
        Create a new admin-level API key for the organization.

        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AdminApiKey]
            The newly created admin API key.
        """
        _response = self._client_wrapper.httpx_client.request(
            "organization/admin_api_keys",
            method="POST",
            json={
                "name": name,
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
                    AdminApiKey,
                    parse_obj_as(
                        type_=AdminApiKey,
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

    def admin_api_keys_get(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AdminApiKey]:
        """
        Get details for a specific organization API key by its ID.

        Parameters
        ----------
        key_id : str
            The ID of the API key.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AdminApiKey]
            Details of the requested API key.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"organization/admin_api_keys/{encode_path_param(key_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AdminApiKey,
                    parse_obj_as(
                        type_=AdminApiKey,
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

    def admin_api_keys_delete(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AdminApiKeysDeleteResponse]:
        """
        Delete the specified admin API key.

        Parameters
        ----------
        key_id : str
            The ID of the API key to be deleted.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AdminApiKeysDeleteResponse]
            Confirmation that the API key was deleted.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"organization/admin_api_keys/{encode_path_param(key_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AdminApiKeysDeleteResponse,
                    parse_obj_as(
                        type_=AdminApiKeysDeleteResponse,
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


class AsyncRawFernApi:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def admin_api_keys_list(
        self,
        *,
        after: typing.Optional[str] = None,
        order: typing.Optional[AdminApiKeysListRequestOrder] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiKeyList]:
        """
        Retrieve a paginated list of organization admin API keys.

        Parameters
        ----------
        after : typing.Optional[str]
            Return keys with IDs that come after this ID in the pagination order.

        order : typing.Optional[AdminApiKeysListRequestOrder]
            Order results by creation time, ascending or descending.

        limit : typing.Optional[int]
            Maximum number of keys to return.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiKeyList]
            A list of organization API keys.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "organization/admin_api_keys",
            method="GET",
            params={
                "after": after,
                "order": order,
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ApiKeyList,
                    parse_obj_as(
                        type_=ApiKeyList,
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

    async def admin_api_keys_create(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AdminApiKey]:
        """
        Create a new admin-level API key for the organization.

        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AdminApiKey]
            The newly created admin API key.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "organization/admin_api_keys",
            method="POST",
            json={
                "name": name,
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
                    AdminApiKey,
                    parse_obj_as(
                        type_=AdminApiKey,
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

    async def admin_api_keys_get(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AdminApiKey]:
        """
        Get details for a specific organization API key by its ID.

        Parameters
        ----------
        key_id : str
            The ID of the API key.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AdminApiKey]
            Details of the requested API key.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"organization/admin_api_keys/{encode_path_param(key_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AdminApiKey,
                    parse_obj_as(
                        type_=AdminApiKey,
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

    async def admin_api_keys_delete(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AdminApiKeysDeleteResponse]:
        """
        Delete the specified admin API key.

        Parameters
        ----------
        key_id : str
            The ID of the API key to be deleted.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AdminApiKeysDeleteResponse]
            Confirmation that the API key was deleted.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"organization/admin_api_keys/{encode_path_param(key_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AdminApiKeysDeleteResponse,
                    parse_obj_as(
                        type_=AdminApiKeysDeleteResponse,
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
