

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAudioClient, RawAudioClient
from .types.delete_audio_clip_response import DeleteAudioClipResponse
from .types.list_audio_clips_response_item import ListAudioClipsResponseItem
from .types.upload_audio_clip_response import UploadAudioClipResponse


OMIT = typing.cast(typing.Any, ...)


class AudioClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAudioClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAudioClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAudioClient
        """
        return self._raw_client

    def list_audio_clips(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ListAudioClipsResponseItem]:
        """
        The `/sim/audio/file/` store as JSON (requires `audio_enabled=true` — otherwise `404`).
        `ready=false` marks a clip whose upload has not committed yet.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ListAudioClipsResponseItem]
            The clip list.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.audio.list_audio_clips()
        """
        _response = self._raw_client.list_audio_clips(request_options=request_options)
        return _response.data

    def upload_audio_clip_post(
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
            The clip name (single component, ≤ 64 chars, `[A-Za-z0-9._-]`).

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        offset : typing.Optional[int]

        complete : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
        """
        _response = self._raw_client.upload_audio_clip_post(
            name, request=request, offset=offset, complete=complete, request_options=request_options
        )
        return _response.data

    def upload_audio_clip(
        self,
        name: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        offset: typing.Optional[int] = None,
        complete: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UploadAudioClipResponse:
        """
        The one deliberately transport-specific route — the `/v1/fs` field write is UTF-8 text and
        bodies cap at 1 MiB, so binary clip bytes get a raw-body route. A plain upload (no query)
        replaces the clip and commits immediately. Files over the 1 MiB request cap upload in
        chunks: every chunk passes `complete=0` except the last, and each chunk's `offset` must
        equal the bytes sent so far (append-by-position; out-of-order → `400 EINVAL`). The commit
        (`complete=1`, the default) mirrors the 9p clunk: only then does the clip become playable.

        Parameters
        ----------
        name : str
            The clip name (single component, ≤ 64 chars, `[A-Za-z0-9._-]`).

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        offset : typing.Optional[int]
            Byte position of this chunk; `0` starts a fresh (truncated) upload.

        complete : typing.Optional[int]
            `0` keeps the upload open for more chunks; `1` (default) commits.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadAudioClipResponse
            Chunk accepted (and committed when `complete=1`).
        """
        _response = self._raw_client.upload_audio_clip(
            name, request=request, offset=offset, complete=complete, request_options=request_options
        )
        return _response.data

    def delete_audio_clip(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteAudioClipResponse:
        """
        The name frees immediately; channels already playing it finish naturally.

        Parameters
        ----------
        name : str
            The clip name (single component, ≤ 64 chars, `[A-Za-z0-9._-]`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteAudioClipResponse
            The command succeeded.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.audio.delete_audio_clip(
            name="name",
        )
        """
        _response = self._raw_client.delete_audio_clip(name, request_options=request_options)
        return _response.data


class AsyncAudioClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAudioClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAudioClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAudioClient
        """
        return self._raw_client

    async def list_audio_clips(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ListAudioClipsResponseItem]:
        """
        The `/sim/audio/file/` store as JSON (requires `audio_enabled=true` — otherwise `404`).
        `ready=false` marks a clip whose upload has not committed yet.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ListAudioClipsResponseItem]
            The clip list.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.audio.list_audio_clips()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_audio_clips(request_options=request_options)
        return _response.data

    async def upload_audio_clip_post(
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
            The clip name (single component, ≤ 64 chars, `[A-Za-z0-9._-]`).

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        offset : typing.Optional[int]

        complete : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None
        """
        _response = await self._raw_client.upload_audio_clip_post(
            name, request=request, offset=offset, complete=complete, request_options=request_options
        )
        return _response.data

    async def upload_audio_clip(
        self,
        name: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        offset: typing.Optional[int] = None,
        complete: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UploadAudioClipResponse:
        """
        The one deliberately transport-specific route — the `/v1/fs` field write is UTF-8 text and
        bodies cap at 1 MiB, so binary clip bytes get a raw-body route. A plain upload (no query)
        replaces the clip and commits immediately. Files over the 1 MiB request cap upload in
        chunks: every chunk passes `complete=0` except the last, and each chunk's `offset` must
        equal the bytes sent so far (append-by-position; out-of-order → `400 EINVAL`). The commit
        (`complete=1`, the default) mirrors the 9p clunk: only then does the clip become playable.

        Parameters
        ----------
        name : str
            The clip name (single component, ≤ 64 chars, `[A-Za-z0-9._-]`).

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        offset : typing.Optional[int]
            Byte position of this chunk; `0` starts a fresh (truncated) upload.

        complete : typing.Optional[int]
            `0` keeps the upload open for more chunks; `1` (default) commits.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadAudioClipResponse
            Chunk accepted (and committed when `complete=1`).
        """
        _response = await self._raw_client.upload_audio_clip(
            name, request=request, offset=offset, complete=complete, request_options=request_options
        )
        return _response.data

    async def delete_audio_clip(
        self, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteAudioClipResponse:
        """
        The name frees immediately; channels already playing it finish naturally.

        Parameters
        ----------
        name : str
            The clip name (single component, ≤ 64 chars, `[A-Za-z0-9._-]`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteAudioClipResponse
            The command succeeded.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.audio.delete_audio_clip(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_audio_clip(name, request_options=request_options)
        return _response.data
