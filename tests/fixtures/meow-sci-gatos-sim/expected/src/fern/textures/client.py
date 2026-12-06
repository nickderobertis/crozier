

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawTexturesClient, RawTexturesClient
from .types.delete_clutter_texture_response import DeleteClutterTextureResponse
from .types.list_clutter_textures_response_item import ListClutterTexturesResponseItem
from .types.upload_clutter_texture_response import UploadClutterTextureResponse


OMIT = typing.cast(typing.Any, ...)


class TexturesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTexturesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTexturesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTexturesClient
        """
        return self._raw_client

    def list_clutter_textures(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ListClutterTexturesResponseItem]:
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
        typing.List[ListClutterTexturesResponseItem]
            The image list.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.textures.list_clutter_textures()
        """
        _response = self._raw_client.list_clutter_textures(request_options=request_options)
        return _response.data

    def upload_clutter_texture_post(
        self,
        name: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        offset: typing.Optional[int] = None,
        complete: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None
        """
        _response = self._raw_client.upload_clutter_texture_post(
            name, request=request, offset=offset, complete=complete, request_options=request_options
        )
        return _response.data

    def upload_clutter_texture(
        self,
        name: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        offset: typing.Optional[int] = None,
        complete: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UploadClutterTextureResponse:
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
        UploadClutterTextureResponse
            Chunk accepted (and committed when `complete=1`).
        """
        _response = self._raw_client.upload_clutter_texture(
            name, request=request, offset=offset, complete=complete, request_options=request_options
        )
        return _response.data

    def delete_clutter_texture(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteClutterTextureResponse:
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
        DeleteClutterTextureResponse
            The command succeeded.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.textures.delete_clutter_texture(
            name="name",
        )
        """
        _response = self._raw_client.delete_clutter_texture(name, request_options=request_options)
        return _response.data


class AsyncTexturesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTexturesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTexturesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTexturesClient
        """
        return self._raw_client

    async def list_clutter_textures(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ListClutterTexturesResponseItem]:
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
        typing.List[ListClutterTexturesResponseItem]
            The image list.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.textures.list_clutter_textures()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_clutter_textures(request_options=request_options)
        return _response.data

    async def upload_clutter_texture_post(
        self,
        name: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        offset: typing.Optional[int] = None,
        complete: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None
        """
        _response = await self._raw_client.upload_clutter_texture_post(
            name, request=request, offset=offset, complete=complete, request_options=request_options
        )
        return _response.data

    async def upload_clutter_texture(
        self,
        name: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        offset: typing.Optional[int] = None,
        complete: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UploadClutterTextureResponse:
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
        UploadClutterTextureResponse
            Chunk accepted (and committed when `complete=1`).
        """
        _response = await self._raw_client.upload_clutter_texture(
            name, request=request, offset=offset, complete=complete, request_options=request_options
        )
        return _response.data

    async def delete_clutter_texture(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteClutterTextureResponse:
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
        DeleteClutterTextureResponse
            The command succeeded.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.textures.delete_clutter_texture(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_clutter_texture(name, request_options=request_options)
        return _response.data
