

import contextlib
import json
import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param, jsonable_encoder
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.not_found_error import NotFoundError
from ..errors.unauthorized_error import UnauthorizedError
from .types.ankole_web_ai_gateway_files_controller_create_request_expires_after import (
    AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfter,
)
from .types.ankole_web_ai_gateway_files_controller_create_request_purpose import (
    AnkoleWebAiGatewayFilesControllerCreateRequestPurpose,
)
from .types.ankole_web_ai_gateway_files_controller_create_response import (
    AnkoleWebAiGatewayFilesControllerCreateResponse,
)
from .types.ankole_web_ai_gateway_files_controller_delete_response import (
    AnkoleWebAiGatewayFilesControllerDeleteResponse,
)
from .types.ankole_web_ai_gateway_files_controller_index_request_order import (
    AnkoleWebAiGatewayFilesControllerIndexRequestOrder,
)
from .types.ankole_web_ai_gateway_files_controller_index_request_purpose import (
    AnkoleWebAiGatewayFilesControllerIndexRequestPurpose,
)
from .types.ankole_web_ai_gateway_files_controller_index_response import AnkoleWebAiGatewayFilesControllerIndexResponse
from .types.ankole_web_ai_gateway_files_controller_show_response import AnkoleWebAiGatewayFilesControllerShowResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAiGatewayFilesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    @contextlib.contextmanager
    def ankole_web_ai_gateway_files_controller_content(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Parameters
        ----------
        file_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            File bytes
        """
        with self._client_wrapper.httpx_client.stream(
            f"api/v1/ai-gateway/files/{encode_path_param(file_id)}/content",
            method="GET",
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
                    if _response.status_code == 401:
                        raise UnauthorizedError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                typing.Any,
                                parse_obj_as(
                                    type_=typing.Any,
                                    object_=_response.json(),
                                ),
                            ),
                        )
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
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()

    def ankole_web_ai_gateway_files_controller_show(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AnkoleWebAiGatewayFilesControllerShowResponse]:
        """
        Parameters
        ----------
        file_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AnkoleWebAiGatewayFilesControllerShowResponse]
            File object
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/ai-gateway/files/{encode_path_param(file_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AnkoleWebAiGatewayFilesControllerShowResponse,
                    parse_obj_as(
                        type_=AnkoleWebAiGatewayFilesControllerShowResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_ai_gateway_files_controller_delete(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AnkoleWebAiGatewayFilesControllerDeleteResponse]:
        """
        Parameters
        ----------
        file_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AnkoleWebAiGatewayFilesControllerDeleteResponse]
            Deleted file
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/ai-gateway/files/{encode_path_param(file_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AnkoleWebAiGatewayFilesControllerDeleteResponse,
                    parse_obj_as(
                        type_=AnkoleWebAiGatewayFilesControllerDeleteResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_ai_gateway_files_controller_index(
        self,
        *,
        after: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        order: typing.Optional[AnkoleWebAiGatewayFilesControllerIndexRequestOrder] = None,
        purpose: typing.Optional[AnkoleWebAiGatewayFilesControllerIndexRequestPurpose] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AnkoleWebAiGatewayFilesControllerIndexResponse]:
        """
        Parameters
        ----------
        after : typing.Optional[str]


        limit : typing.Optional[int]


        order : typing.Optional[AnkoleWebAiGatewayFilesControllerIndexRequestOrder]


        purpose : typing.Optional[AnkoleWebAiGatewayFilesControllerIndexRequestPurpose]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AnkoleWebAiGatewayFilesControllerIndexResponse]
            File list
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/ai-gateway/files",
            method="GET",
            params={
                "after": after,
                "limit": limit,
                "order": order,
                "purpose": purpose,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AnkoleWebAiGatewayFilesControllerIndexResponse,
                    parse_obj_as(
                        type_=AnkoleWebAiGatewayFilesControllerIndexResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    def ankole_web_ai_gateway_files_controller_create(
        self,
        *,
        file: core.File,
        purpose: AnkoleWebAiGatewayFilesControllerCreateRequestPurpose,
        expires_after: typing.Optional[AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfter] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AnkoleWebAiGatewayFilesControllerCreateResponse]:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        purpose : AnkoleWebAiGatewayFilesControllerCreateRequestPurpose

        expires_after : typing.Optional[AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfter]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AnkoleWebAiGatewayFilesControllerCreateResponse]
            File object
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/ai-gateway/files",
            method="POST",
            data={
                "expires_after": json.dumps(jsonable_encoder(expires_after)) if expires_after is not OMIT else OMIT,
                "purpose": purpose,
            },
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AnkoleWebAiGatewayFilesControllerCreateResponse,
                    parse_obj_as(
                        type_=AnkoleWebAiGatewayFilesControllerCreateResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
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


class AsyncRawAiGatewayFilesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    @contextlib.asynccontextmanager
    async def ankole_web_ai_gateway_files_controller_content(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Parameters
        ----------
        file_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            File bytes
        """
        async with self._client_wrapper.httpx_client.stream(
            f"api/v1/ai-gateway/files/{encode_path_param(file_id)}/content",
            method="GET",
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return AsyncHttpResponse(
                            response=_response,
                            data=(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size)),
                        )
                    await _response.aread()
                    if _response.status_code == 401:
                        raise UnauthorizedError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                typing.Any,
                                parse_obj_as(
                                    type_=typing.Any,
                                    object_=_response.json(),
                                ),
                            ),
                        )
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
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()

    async def ankole_web_ai_gateway_files_controller_show(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AnkoleWebAiGatewayFilesControllerShowResponse]:
        """
        Parameters
        ----------
        file_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AnkoleWebAiGatewayFilesControllerShowResponse]
            File object
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/ai-gateway/files/{encode_path_param(file_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AnkoleWebAiGatewayFilesControllerShowResponse,
                    parse_obj_as(
                        type_=AnkoleWebAiGatewayFilesControllerShowResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_ai_gateway_files_controller_delete(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AnkoleWebAiGatewayFilesControllerDeleteResponse]:
        """
        Parameters
        ----------
        file_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AnkoleWebAiGatewayFilesControllerDeleteResponse]
            Deleted file
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/ai-gateway/files/{encode_path_param(file_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AnkoleWebAiGatewayFilesControllerDeleteResponse,
                    parse_obj_as(
                        type_=AnkoleWebAiGatewayFilesControllerDeleteResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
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
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_ai_gateway_files_controller_index(
        self,
        *,
        after: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        order: typing.Optional[AnkoleWebAiGatewayFilesControllerIndexRequestOrder] = None,
        purpose: typing.Optional[AnkoleWebAiGatewayFilesControllerIndexRequestPurpose] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AnkoleWebAiGatewayFilesControllerIndexResponse]:
        """
        Parameters
        ----------
        after : typing.Optional[str]


        limit : typing.Optional[int]


        order : typing.Optional[AnkoleWebAiGatewayFilesControllerIndexRequestOrder]


        purpose : typing.Optional[AnkoleWebAiGatewayFilesControllerIndexRequestPurpose]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AnkoleWebAiGatewayFilesControllerIndexResponse]
            File list
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/ai-gateway/files",
            method="GET",
            params={
                "after": after,
                "limit": limit,
                "order": order,
                "purpose": purpose,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AnkoleWebAiGatewayFilesControllerIndexResponse,
                    parse_obj_as(
                        type_=AnkoleWebAiGatewayFilesControllerIndexResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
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

    async def ankole_web_ai_gateway_files_controller_create(
        self,
        *,
        file: core.File,
        purpose: AnkoleWebAiGatewayFilesControllerCreateRequestPurpose,
        expires_after: typing.Optional[AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfter] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AnkoleWebAiGatewayFilesControllerCreateResponse]:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        purpose : AnkoleWebAiGatewayFilesControllerCreateRequestPurpose

        expires_after : typing.Optional[AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfter]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AnkoleWebAiGatewayFilesControllerCreateResponse]
            File object
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/ai-gateway/files",
            method="POST",
            data={
                "expires_after": json.dumps(jsonable_encoder(expires_after)) if expires_after is not OMIT else OMIT,
                "purpose": purpose,
            },
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AnkoleWebAiGatewayFilesControllerCreateResponse,
                    parse_obj_as(
                        type_=AnkoleWebAiGatewayFilesControllerCreateResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Dict[str, typing.Any],
                        parse_obj_as(
                            type_=typing.Dict[str, typing.Any],
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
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
