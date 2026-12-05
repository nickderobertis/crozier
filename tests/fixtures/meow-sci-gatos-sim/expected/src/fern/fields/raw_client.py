

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.conflict_error import ConflictError
from ..errors.forbidden_error import ForbiddenError
from ..errors.gateway_timeout_error import GatewayTimeoutError
from ..errors.not_found_error import NotFoundError
from ..errors.not_implemented_error import NotImplementedError
from ..types.error import Error
from .types.read_field_request_stream import ReadFieldRequestStream
from .types.write_field_response import WriteFieldResponse
from pydantic import ValidationError


class RawFieldsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def read_field(
        self,
        path: str,
        *,
        stream: typing.Optional[ReadFieldRequestStream] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[str]:
        """
        Returns the raw value of one field as `text/plain` (with a trailing newline, mirroring the
        `/sim` file convention). With `?stream=1`, instead returns a `text/event-stream` that emits
        the value whenever it changes.

        Parameters
        ----------
        path : str
            The `/sim`-relative path of a single field, e.g. `time/ut`,
            `vessels/by-id/{id}/altitude/radar`, or `vessels/active/ctl/throttle`. The `active` alias
            resolves to the controlled vessel. May contain slashes.

        stream : typing.Optional[ReadFieldRequestStream]
            When `1`, return an SSE feed of the value on change instead of a single read.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]
            The raw field value (or an SSE feed when `?stream=1`).
        """
        _response = self._client_wrapper.httpx_client.request(
            f"fs/{encode_path_param(path)}",
            method="GET",
            params={
                "stream": stream,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=_response.text)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    def write_field(
        self, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[WriteFieldResponse]:
        """
        Writes one field — the `echo value > file` shape. Control and debug fields actuate
        immediately; on failure the body's `write(2)`-equivalent errno is returned. Read-only fields
        return `403 EACCES`.

        Parameters
        ----------
        path : str
            The `/sim`-relative path of a single field, e.g. `time/ut`,
            `vessels/by-id/{id}/altitude/radar`, or `vessels/active/ctl/throttle`. The `active` alias
            resolves to the controlled vessel. May contain slashes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[WriteFieldResponse]
            The command succeeded.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"fs/{encode_path_param(path)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WriteFieldResponse,
                    parse_obj_as(
                        type_=WriteFieldResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 501:
                raise NotImplementedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 504:
                raise GatewayTimeoutError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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


class AsyncRawFieldsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def read_field(
        self,
        path: str,
        *,
        stream: typing.Optional[ReadFieldRequestStream] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[str]:
        """
        Returns the raw value of one field as `text/plain` (with a trailing newline, mirroring the
        `/sim` file convention). With `?stream=1`, instead returns a `text/event-stream` that emits
        the value whenever it changes.

        Parameters
        ----------
        path : str
            The `/sim`-relative path of a single field, e.g. `time/ut`,
            `vessels/by-id/{id}/altitude/radar`, or `vessels/active/ctl/throttle`. The `active` alias
            resolves to the controlled vessel. May contain slashes.

        stream : typing.Optional[ReadFieldRequestStream]
            When `1`, return an SSE feed of the value on change instead of a single read.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]
            The raw field value (or an SSE feed when `?stream=1`).
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"fs/{encode_path_param(path)}",
            method="GET",
            params={
                "stream": stream,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=_response.text)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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

    async def write_field(
        self, path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[WriteFieldResponse]:
        """
        Writes one field — the `echo value > file` shape. Control and debug fields actuate
        immediately; on failure the body's `write(2)`-equivalent errno is returned. Read-only fields
        return `403 EACCES`.

        Parameters
        ----------
        path : str
            The `/sim`-relative path of a single field, e.g. `time/ut`,
            `vessels/by-id/{id}/altitude/radar`, or `vessels/active/ctl/throttle`. The `active` alias
            resolves to the controlled vessel. May contain slashes.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[WriteFieldResponse]
            The command succeeded.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"fs/{encode_path_param(path)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WriteFieldResponse,
                    parse_obj_as(
                        type_=WriteFieldResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 501:
                raise NotImplementedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 504:
                raise GatewayTimeoutError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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
