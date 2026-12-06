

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
from ..errors.content_too_large_error import ContentTooLargeError
from ..errors.insufficient_storage_error import InsufficientStorageError
from ..errors.not_found_error import NotFoundError
from ..types.error import Error
from .types.delete_clutter_texture_response import DeleteClutterTextureResponse
from .types.list_clutter_textures_response_item import ListClutterTexturesResponseItem
from .types.upload_clutter_texture_response import UploadClutterTextureResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawTexturesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_clutter_textures(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[ListClutterTexturesResponseItem]]:
        """
        The `/sim/paint/textures/file/` store as JSON (requires `paint_textures_enabled=true` —
        otherwise `404`). `kind` is the container sniffed from the magic bytes (`png`, `jpeg`,
        `bmp`, `hdr`, `dds`, `ktx`, `ktx2`, or `unknown`); `ready=false` marks an upload that has
        not committed yet. `/v1/paint/textures/files` is accepted as an alias.

        This listing is also what sticker decals draw from: `/v1/fs/paint/stickers/place` and
        `.../spray` name an image by the `name` column here.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ListClutterTexturesResponseItem]]
            The image list.
        """
        _response = self._client_wrapper.httpx_client.request(
            "paint/texture/files",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ListClutterTexturesResponseItem],
                    parse_obj_as(
                        type_=typing.List[ListClutterTexturesResponseItem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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

    def upload_clutter_texture_post(
        self,
        name: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        offset: typing.Optional[int] = None,
        complete: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        name : str
            The image name (single component, ≤ 64 chars, `[A-Za-z0-9._-]`).

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        offset : typing.Optional[int]

        complete : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"paint/texture/file/{encode_path_param(name)}",
            method="POST",
            params={
                "offset": offset,
                "complete": complete,
            },
            content=request,
            headers={
                "content-type": "application/octet-stream",
            },
            request_options=request_options,
            omit=OMIT,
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

    def upload_clutter_texture(
        self,
        name: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        offset: typing.Optional[int] = None,
        complete: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UploadClutterTextureResponse]:
        """
        The second deliberately transport-specific route, for the same reason as audio: the
        `/v1/fs` field write is UTF-8 text and bodies cap at 1 MiB, so image bytes get a raw-body
        route. Chunking works exactly as the audio route: every chunk passes `complete=0` except
        the last, and each chunk's `offset` must equal the bytes sent so far (append-by-position;
        out-of-order → `400 EINVAL`). The commit (`complete=1`, the default) mirrors the 9p clunk:
        only then is the container sniffed and the image bindable.

        **This route differs from `/audio/file/{name}` in one way.** A request whose
        `Content-Length` exceeds the server's 1 MiB request cap is answered `413 EFBIG` up front —
        the body is never read, so an oversized single-shot upload is refused instead of silently
        committing an empty file. PNGs routinely exceed 1 MiB, so chunking is the normal path, not
        the exception. `/v1/paint/textures/file/{name}` is accepted as an alias.

        Parameters
        ----------
        name : str
            The image name (single component, ≤ 64 chars, `[A-Za-z0-9._-]`).

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        offset : typing.Optional[int]
            Byte position of this chunk; `0` starts a fresh (truncated) upload.

        complete : typing.Optional[int]
            `0` keeps the upload open for more chunks; `1` (default) commits.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UploadClutterTextureResponse]
            Chunk accepted (and committed when `complete=1`).
        """
        _response = self._client_wrapper.httpx_client.request(
            f"paint/texture/file/{encode_path_param(name)}",
            method="PUT",
            params={
                "offset": offset,
                "complete": complete,
            },
            content=request,
            headers={
                "content-type": "application/octet-stream",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UploadClutterTextureResponse,
                    parse_obj_as(
                        type_=UploadClutterTextureResponse,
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
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 507:
                raise InsufficientStorageError(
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

    def delete_clutter_texture(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeleteClutterTextureResponse]:
        """
        The name frees immediately; any binding using it is unbound first, so the stock texture is
        restored rather than left pointing at freed bytes. Sticker decals drawing this image go
        **dormant** (`live=0`, `texture=missing` in `/v1/fs/paint/stickers/status`) rather than being
        deleted, and come back if the same name is re-uploaded.

        Parameters
        ----------
        name : str
            The image name (single component, ≤ 64 chars, `[A-Za-z0-9._-]`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeleteClutterTextureResponse]
            The command succeeded.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"paint/texture/file/{encode_path_param(name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteClutterTextureResponse,
                    parse_obj_as(
                        type_=DeleteClutterTextureResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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


class AsyncRawTexturesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_clutter_textures(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[ListClutterTexturesResponseItem]]:
        """
        The `/sim/paint/textures/file/` store as JSON (requires `paint_textures_enabled=true` —
        otherwise `404`). `kind` is the container sniffed from the magic bytes (`png`, `jpeg`,
        `bmp`, `hdr`, `dds`, `ktx`, `ktx2`, or `unknown`); `ready=false` marks an upload that has
        not committed yet. `/v1/paint/textures/files` is accepted as an alias.

        This listing is also what sticker decals draw from: `/v1/fs/paint/stickers/place` and
        `.../spray` name an image by the `name` column here.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ListClutterTexturesResponseItem]]
            The image list.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "paint/texture/files",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ListClutterTexturesResponseItem],
                    parse_obj_as(
                        type_=typing.List[ListClutterTexturesResponseItem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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

    async def upload_clutter_texture_post(
        self,
        name: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        offset: typing.Optional[int] = None,
        complete: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        name : str
            The image name (single component, ≤ 64 chars, `[A-Za-z0-9._-]`).

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        offset : typing.Optional[int]

        complete : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"paint/texture/file/{encode_path_param(name)}",
            method="POST",
            params={
                "offset": offset,
                "complete": complete,
            },
            content=request,
            headers={
                "content-type": "application/octet-stream",
            },
            request_options=request_options,
            omit=OMIT,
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

    async def upload_clutter_texture(
        self,
        name: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        offset: typing.Optional[int] = None,
        complete: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UploadClutterTextureResponse]:
        """
        The second deliberately transport-specific route, for the same reason as audio: the
        `/v1/fs` field write is UTF-8 text and bodies cap at 1 MiB, so image bytes get a raw-body
        route. Chunking works exactly as the audio route: every chunk passes `complete=0` except
        the last, and each chunk's `offset` must equal the bytes sent so far (append-by-position;
        out-of-order → `400 EINVAL`). The commit (`complete=1`, the default) mirrors the 9p clunk:
        only then is the container sniffed and the image bindable.

        **This route differs from `/audio/file/{name}` in one way.** A request whose
        `Content-Length` exceeds the server's 1 MiB request cap is answered `413 EFBIG` up front —
        the body is never read, so an oversized single-shot upload is refused instead of silently
        committing an empty file. PNGs routinely exceed 1 MiB, so chunking is the normal path, not
        the exception. `/v1/paint/textures/file/{name}` is accepted as an alias.

        Parameters
        ----------
        name : str
            The image name (single component, ≤ 64 chars, `[A-Za-z0-9._-]`).

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        offset : typing.Optional[int]
            Byte position of this chunk; `0` starts a fresh (truncated) upload.

        complete : typing.Optional[int]
            `0` keeps the upload open for more chunks; `1` (default) commits.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UploadClutterTextureResponse]
            Chunk accepted (and committed when `complete=1`).
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"paint/texture/file/{encode_path_param(name)}",
            method="PUT",
            params={
                "offset": offset,
                "complete": complete,
            },
            content=request,
            headers={
                "content-type": "application/octet-stream",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UploadClutterTextureResponse,
                    parse_obj_as(
                        type_=UploadClutterTextureResponse,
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
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 507:
                raise InsufficientStorageError(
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

    async def delete_clutter_texture(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeleteClutterTextureResponse]:
        """
        The name frees immediately; any binding using it is unbound first, so the stock texture is
        restored rather than left pointing at freed bytes. Sticker decals drawing this image go
        **dormant** (`live=0`, `texture=missing` in `/v1/fs/paint/stickers/status`) rather than being
        deleted, and come back if the same name is re-uploaded.

        Parameters
        ----------
        name : str
            The image name (single component, ≤ 64 chars, `[A-Za-z0-9._-]`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeleteClutterTextureResponse]
            The command succeeded.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"paint/texture/file/{encode_path_param(name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeleteClutterTextureResponse,
                    parse_obj_as(
                        type_=DeleteClutterTextureResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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
