

import contextlib
import typing
from json.decoder import JSONDecodeError
from logging import error, warning

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.http_sse._api import EventSource
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as, parse_sse_obj
from ..core.request_options import RequestOptions
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.album_media import AlbumMedia
from ..types.http_validation_error import HttpValidationError
from ..types.import_completed import ImportCompleted
from ..types.picker_session_id import PickerSessionId
from .types.add_device_request_context import AddDeviceRequestContext
from .types.add_google_media_response_item import AddGoogleMediaResponseItem
from .types.google_import_request_context import GoogleImportRequestContext
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawExternalMediaClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def add_device(
        self,
        aid: str,
        *,
        context: AddDeviceRequestContext,
        files: typing.List[core.File],
        step_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ImportCompleted]:
        """
        Parameters
        ----------
        aid : str

        context : AddDeviceRequestContext

        files : typing.List[core.File]
            See core.File for more documentation

        step_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ImportCompleted]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/external-media/add/device",
            method="POST",
            data={
                "context": context,
                "step_id": step_id,
            },
            files={
                "files": files,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ImportCompleted,
                    parse_obj_as(
                        type_=ImportCompleted,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def replace_device(
        self, aid: str, *, media_name: str, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AlbumMedia]:
        """
        Parameters
        ----------
        aid : str

        media_name : str

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AlbumMedia]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/external-media/replace/device",
            method="POST",
            data={
                "media_name": media_name,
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
                    AlbumMedia,
                    parse_obj_as(
                        type_=AlbumMedia,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    def undo_replacement(
        self, aid: str, media_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AlbumMedia]:
        """
        Parameters
        ----------
        aid : str

        media_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AlbumMedia]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/external-media/undo/{encode_path_param(media_name)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AlbumMedia,
                    parse_obj_as(
                        type_=AlbumMedia,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    @contextlib.contextmanager
    def add_google_media(
        self,
        aid: str,
        *,
        context: GoogleImportRequestContext,
        session_id: PickerSessionId,
        step_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[HttpResponse[typing.Iterator[typing.List[AddGoogleMediaResponseItem]]]]:
        """
        Parameters
        ----------
        aid : str

        context : GoogleImportRequestContext

        session_id : PickerSessionId

        step_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[HttpResponse[typing.Iterator[typing.List[AddGoogleMediaResponseItem]]]]
            Successful Response
        """
        with self._client_wrapper.httpx_client.stream(
            f"api/v1/albums/{encode_path_param(aid)}/external-media/add/google",
            method="POST",
            json={
                "context": context,
                "step_id": step_id,
                "session_id": session_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[typing.List[AddGoogleMediaResponseItem]]]:
                try:
                    if 200 <= _response.status_code < 300:

                        def _iter():
                            _event_source = EventSource(_response)
                            for _sse in _event_source.iter_sse():
                                if _sse.data == None:
                                    return
                                if len(_sse.data) == 0:
                                    continue
                                try:
                                    yield typing.cast(
                                        typing.List[AddGoogleMediaResponseItem],
                                        parse_sse_obj(
                                            sse=_sse,
                                            type_=typing.List[AddGoogleMediaResponseItem],
                                        ),
                                    )
                                except JSONDecodeError as e:
                                    warning(f"Skipping SSE event with invalid JSON: {e}, sse: {_sse!r}")
                                except (TypeError, ValueError, KeyError, AttributeError) as e:
                                    warning(
                                        f"Skipping SSE event due to model construction error: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                                except Exception as e:
                                    error(
                                        f"Unexpected error processing SSE event: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                            return

                        return HttpResponse(response=_response, data=_iter())
                    _response.read()
                    if _response.status_code == 422:
                        raise UnprocessableEntityError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                HttpValidationError,
                                parse_obj_as(
                                    type_=HttpValidationError,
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

    def replace_google_media(
        self,
        aid: str,
        *,
        media_name: str,
        session_id: PickerSessionId,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AlbumMedia]:
        """
        Parameters
        ----------
        aid : str

        media_name : str

        session_id : PickerSessionId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AlbumMedia]
            Successful Response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/external-media/replace/google",
            method="POST",
            json={
                "media_name": media_name,
                "session_id": session_id,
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
                    AlbumMedia,
                    parse_obj_as(
                        type_=AlbumMedia,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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


class AsyncRawExternalMediaClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def add_device(
        self,
        aid: str,
        *,
        context: AddDeviceRequestContext,
        files: typing.List[core.File],
        step_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ImportCompleted]:
        """
        Parameters
        ----------
        aid : str

        context : AddDeviceRequestContext

        files : typing.List[core.File]
            See core.File for more documentation

        step_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ImportCompleted]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/external-media/add/device",
            method="POST",
            data={
                "context": context,
                "step_id": step_id,
            },
            files={
                "files": files,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ImportCompleted,
                    parse_obj_as(
                        type_=ImportCompleted,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def replace_device(
        self, aid: str, *, media_name: str, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AlbumMedia]:
        """
        Parameters
        ----------
        aid : str

        media_name : str

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AlbumMedia]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/external-media/replace/device",
            method="POST",
            data={
                "media_name": media_name,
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
                    AlbumMedia,
                    parse_obj_as(
                        type_=AlbumMedia,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    async def undo_replacement(
        self, aid: str, media_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AlbumMedia]:
        """
        Parameters
        ----------
        aid : str

        media_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AlbumMedia]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/external-media/undo/{encode_path_param(media_name)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AlbumMedia,
                    parse_obj_as(
                        type_=AlbumMedia,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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

    @contextlib.asynccontextmanager
    async def add_google_media(
        self,
        aid: str,
        *,
        context: GoogleImportRequestContext,
        session_id: PickerSessionId,
        step_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[typing.List[AddGoogleMediaResponseItem]]]]:
        """
        Parameters
        ----------
        aid : str

        context : GoogleImportRequestContext

        session_id : PickerSessionId

        step_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[typing.List[AddGoogleMediaResponseItem]]]]
            Successful Response
        """
        async with self._client_wrapper.httpx_client.stream(
            f"api/v1/albums/{encode_path_param(aid)}/external-media/add/google",
            method="POST",
            json={
                "context": context,
                "step_id": step_id,
                "session_id": session_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[typing.List[AddGoogleMediaResponseItem]]]:
                try:
                    if 200 <= _response.status_code < 300:

                        async def _iter():
                            _event_source = EventSource(_response)
                            async for _sse in _event_source.aiter_sse():
                                if _sse.data == None:
                                    return
                                if len(_sse.data) == 0:
                                    continue
                                try:
                                    yield typing.cast(
                                        typing.List[AddGoogleMediaResponseItem],
                                        parse_sse_obj(
                                            sse=_sse,
                                            type_=typing.List[AddGoogleMediaResponseItem],
                                        ),
                                    )
                                except JSONDecodeError as e:
                                    warning(f"Skipping SSE event with invalid JSON: {e}, sse: {_sse!r}")
                                except (TypeError, ValueError, KeyError, AttributeError) as e:
                                    warning(
                                        f"Skipping SSE event due to model construction error: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                                except Exception as e:
                                    error(
                                        f"Unexpected error processing SSE event: {type(e).__name__}: {e}, sse: {_sse!r}"
                                    )
                            return

                        return AsyncHttpResponse(response=_response, data=_iter())
                    await _response.aread()
                    if _response.status_code == 422:
                        raise UnprocessableEntityError(
                            headers=dict(_response.headers),
                            body=typing.cast(
                                HttpValidationError,
                                parse_obj_as(
                                    type_=HttpValidationError,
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

    async def replace_google_media(
        self,
        aid: str,
        *,
        media_name: str,
        session_id: PickerSessionId,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AlbumMedia]:
        """
        Parameters
        ----------
        aid : str

        media_name : str

        session_id : PickerSessionId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AlbumMedia]
            Successful Response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/albums/{encode_path_param(aid)}/external-media/replace/google",
            method="POST",
            json={
                "media_name": media_name,
                "session_id": session_id,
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
                    AlbumMedia,
                    parse_obj_as(
                        type_=AlbumMedia,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        HttpValidationError,
                        parse_obj_as(
                            type_=HttpValidationError,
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
