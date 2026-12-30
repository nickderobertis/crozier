

import datetime as dt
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
from ..types.interceptor_hook import InterceptorHook
from ..types.interceptor_mode import InterceptorMode
from ..types.interceptor_type import InterceptorType
from .types.get_interceptors_interceptor_id_response import GetInterceptorsInterceptorIdResponse
from .types.get_interceptors_response import GetInterceptorsResponse
from .types.post_interceptors_response import PostInterceptorsResponse
from .types.put_interceptors_interceptor_id_response import PutInterceptorsInterceptorIdResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawInterceptorsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_interceptors(
        self, *, enabled: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetInterceptorsResponse]:
        """
        Parameters
        ----------
        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetInterceptorsResponse]
            Interceptor list
        """
        _response = self._client_wrapper.httpx_client.request(
            "interceptors",
            method="GET",
            params={
                "enabled": enabled,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetInterceptorsResponse,
                    parse_obj_as(
                        type_=GetInterceptorsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def create_interceptor(
        self,
        *,
        interceptor_id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[InterceptorType] = OMIT,
        hooks: typing.Optional[typing.Sequence[InterceptorHook]] = OMIT,
        mode: typing.Optional[InterceptorMode] = OMIT,
        fail_open: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostInterceptorsResponse]:
        """
        Parameters
        ----------
        interceptor_id : typing.Optional[int]

        name : typing.Optional[str]

        version : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[InterceptorType]

        hooks : typing.Optional[typing.Sequence[InterceptorHook]]

        mode : typing.Optional[InterceptorMode]

        fail_open : typing.Optional[bool]

        enabled : typing.Optional[bool]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostInterceptorsResponse]
            Created interceptor
        """
        _response = self._client_wrapper.httpx_client.request(
            "interceptors",
            method="POST",
            json={
                "interceptorId": interceptor_id,
                "name": name,
                "version": version,
                "description": description,
                "type": type,
                "hooks": convert_and_respect_annotation_metadata(
                    object_=hooks, annotation=typing.Sequence[InterceptorHook], direction="write"
                ),
                "mode": mode,
                "failOpen": fail_open,
                "enabled": enabled,
                "createdAt": created_at,
                "updatedAt": updated_at,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostInterceptorsResponse,
                    parse_obj_as(
                        type_=PostInterceptorsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def get_interceptor(
        self, interceptor_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetInterceptorsInterceptorIdResponse]:
        """
        Parameters
        ----------
        interceptor_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetInterceptorsInterceptorIdResponse]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"interceptors/{encode_path_param(interceptor_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetInterceptorsInterceptorIdResponse,
                    parse_obj_as(
                        type_=GetInterceptorsInterceptorIdResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def update_interceptor(
        self,
        interceptor_id_: int,
        *,
        interceptor_id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[InterceptorType] = OMIT,
        hooks: typing.Optional[typing.Sequence[InterceptorHook]] = OMIT,
        mode: typing.Optional[InterceptorMode] = OMIT,
        fail_open: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PutInterceptorsInterceptorIdResponse]:
        """
        Parameters
        ----------
        interceptor_id_ : int

        interceptor_id : typing.Optional[int]

        name : typing.Optional[str]

        version : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[InterceptorType]

        hooks : typing.Optional[typing.Sequence[InterceptorHook]]

        mode : typing.Optional[InterceptorMode]

        fail_open : typing.Optional[bool]

        enabled : typing.Optional[bool]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PutInterceptorsInterceptorIdResponse]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"interceptors/{encode_path_param(interceptor_id_)}",
            method="PUT",
            json={
                "interceptorId": interceptor_id,
                "name": name,
                "version": version,
                "description": description,
                "type": type,
                "hooks": convert_and_respect_annotation_metadata(
                    object_=hooks, annotation=typing.Sequence[InterceptorHook], direction="write"
                ),
                "mode": mode,
                "failOpen": fail_open,
                "enabled": enabled,
                "createdAt": created_at,
                "updatedAt": updated_at,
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
                    PutInterceptorsInterceptorIdResponse,
                    parse_obj_as(
                        type_=PutInterceptorsInterceptorIdResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def delete_interceptor(
        self, interceptor_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        interceptor_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"interceptors/{encode_path_param(interceptor_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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


class AsyncRawInterceptorsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_interceptors(
        self, *, enabled: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetInterceptorsResponse]:
        """
        Parameters
        ----------
        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetInterceptorsResponse]
            Interceptor list
        """
        _response = await self._client_wrapper.httpx_client.request(
            "interceptors",
            method="GET",
            params={
                "enabled": enabled,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetInterceptorsResponse,
                    parse_obj_as(
                        type_=GetInterceptorsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def create_interceptor(
        self,
        *,
        interceptor_id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[InterceptorType] = OMIT,
        hooks: typing.Optional[typing.Sequence[InterceptorHook]] = OMIT,
        mode: typing.Optional[InterceptorMode] = OMIT,
        fail_open: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostInterceptorsResponse]:
        """
        Parameters
        ----------
        interceptor_id : typing.Optional[int]

        name : typing.Optional[str]

        version : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[InterceptorType]

        hooks : typing.Optional[typing.Sequence[InterceptorHook]]

        mode : typing.Optional[InterceptorMode]

        fail_open : typing.Optional[bool]

        enabled : typing.Optional[bool]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostInterceptorsResponse]
            Created interceptor
        """
        _response = await self._client_wrapper.httpx_client.request(
            "interceptors",
            method="POST",
            json={
                "interceptorId": interceptor_id,
                "name": name,
                "version": version,
                "description": description,
                "type": type,
                "hooks": convert_and_respect_annotation_metadata(
                    object_=hooks, annotation=typing.Sequence[InterceptorHook], direction="write"
                ),
                "mode": mode,
                "failOpen": fail_open,
                "enabled": enabled,
                "createdAt": created_at,
                "updatedAt": updated_at,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostInterceptorsResponse,
                    parse_obj_as(
                        type_=PostInterceptorsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def get_interceptor(
        self, interceptor_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetInterceptorsInterceptorIdResponse]:
        """
        Parameters
        ----------
        interceptor_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetInterceptorsInterceptorIdResponse]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"interceptors/{encode_path_param(interceptor_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetInterceptorsInterceptorIdResponse,
                    parse_obj_as(
                        type_=GetInterceptorsInterceptorIdResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def update_interceptor(
        self,
        interceptor_id_: int,
        *,
        interceptor_id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        version: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        type: typing.Optional[InterceptorType] = OMIT,
        hooks: typing.Optional[typing.Sequence[InterceptorHook]] = OMIT,
        mode: typing.Optional[InterceptorMode] = OMIT,
        fail_open: typing.Optional[bool] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PutInterceptorsInterceptorIdResponse]:
        """
        Parameters
        ----------
        interceptor_id_ : int

        interceptor_id : typing.Optional[int]

        name : typing.Optional[str]

        version : typing.Optional[str]

        description : typing.Optional[str]

        type : typing.Optional[InterceptorType]

        hooks : typing.Optional[typing.Sequence[InterceptorHook]]

        mode : typing.Optional[InterceptorMode]

        fail_open : typing.Optional[bool]

        enabled : typing.Optional[bool]

        created_at : typing.Optional[dt.datetime]

        updated_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PutInterceptorsInterceptorIdResponse]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"interceptors/{encode_path_param(interceptor_id_)}",
            method="PUT",
            json={
                "interceptorId": interceptor_id,
                "name": name,
                "version": version,
                "description": description,
                "type": type,
                "hooks": convert_and_respect_annotation_metadata(
                    object_=hooks, annotation=typing.Sequence[InterceptorHook], direction="write"
                ),
                "mode": mode,
                "failOpen": fail_open,
                "enabled": enabled,
                "createdAt": created_at,
                "updatedAt": updated_at,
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
                    PutInterceptorsInterceptorIdResponse,
                    parse_obj_as(
                        type_=PutInterceptorsInterceptorIdResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def delete_interceptor(
        self, interceptor_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        interceptor_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"interceptors/{encode_path_param(interceptor_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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
