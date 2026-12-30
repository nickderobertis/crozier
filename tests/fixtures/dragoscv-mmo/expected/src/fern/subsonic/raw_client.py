

import contextlib
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.request_options import RequestOptions
from .types.subsonic_call_request_f import SubsonicCallRequestF
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSubsonicClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    @contextlib.contextmanager
    def call(
        self,
        method: str,
        *,
        u: typing.Optional[str] = None,
        p: typing.Optional[str] = None,
        t: typing.Optional[str] = None,
        s: typing.Optional[str] = None,
        api_key: typing.Optional[str] = None,
        v: typing.Optional[str] = None,
        c: typing.Optional[str] = None,
        f: typing.Optional[SubsonicCallRequestF] = None,
        callback: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Mounted without the companion device-token middleware. Authentication
        comes from query parameters, one of: `apiKey=<deviceToken>`;
        `u` + `t` + `s` where `t = md5(deviceToken + s)`; or `u` + `p`
        (plain or `enc:<hex>`). The username is informational. Mixing
        mechanisms answers error code 43, missing credentials 10, wrong
        credentials 40, unknown method 70. API-level errors are returned
        with HTTP 200 inside the envelope.

        `f=json` returns `{"subsonic-response": {...}}`, `f=jsonp` wraps it in
        `callback(...)`, the default is XML. `stream`, `download` and
        `getCoverArt` write the media bytes directly (range-aware).

        Parameters
        ----------
        method : str
            Subsonic method name, with or without the `.view` suffix — for
            example `ping.view`, `getArtists.view`, `search3`, `stream`,
            `getCoverArt`. Implemented: ping, getLicense,
            getOpenSubsonicExtensions, getMusicFolders, getIndexes, getArtists,
            getArtist, getAlbum, getSong, getGenres, getAlbumList2,
            getRandomSongs, getSongsByGenre, getStarred2, search3, star, unstar,
            setRating, scrobble, getPlaylists, getPlaylist, createPlaylist,
            updatePlaylist, deletePlaylist, stream, download, getCoverArt,
            getLyricsBySongId, getUser, getScanStatus, startScan.

        u : typing.Optional[str]
            Username (any value).

        p : typing.Optional[str]
            Device token, plain or enc:<hex>.

        t : typing.Optional[str]
            `md5(deviceToken + s)` as lowercase hex.

        s : typing.Optional[str]
            Salt for `t`.

        api_key : typing.Optional[str]
            Device token (OpenSubsonic API key auth).

        v : typing.Optional[str]
            Client API version.

        c : typing.Optional[str]
            Client name.

        f : typing.Optional[SubsonicCallRequestF]

        callback : typing.Optional[str]
            JSONP callback name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            Envelope (JSON, XML or JSONP) or media bytes
        """
        with self._client_wrapper.httpx_client.stream(
            f"rest/{encode_path_param(method)}",
            method="GET",
            params={
                "u": u,
                "p": p,
                "t": t,
                "s": s,
                "apiKey": api_key,
                "v": v,
                "c": c,
                "f": f,
                "callback": callback,
            },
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

    @contextlib.contextmanager
    def call_post(
        self,
        method: str,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Same as the GET form (`formPost` extension); form fields are merged with the query string.

        Parameters
        ----------
        method : str
            Subsonic method name, with or without the `.view` suffix — for
            example `ping.view`, `getArtists.view`, `search3`, `stream`,
            `getCoverArt`. Implemented: ping, getLicense,
            getOpenSubsonicExtensions, getMusicFolders, getIndexes, getArtists,
            getArtist, getAlbum, getSong, getGenres, getAlbumList2,
            getRandomSongs, getSongsByGenre, getStarred2, search3, star, unstar,
            setRating, scrobble, getPlaylists, getPlaylist, createPlaylist,
            updatePlaylist, deletePlaylist, stream, download, getCoverArt,
            getLyricsBySongId, getUser, getScanStatus, startScan.

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            Envelope (JSON, XML or JSONP) or media bytes
        """
        with self._client_wrapper.httpx_client.stream(
            f"rest/{encode_path_param(method)}",
            method="POST",
            data=request,
            headers={
                "content-type": "application/x-www-form-urlencoded",
            },
            request_options=request_options,
            omit=OMIT,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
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


class AsyncRawSubsonicClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    @contextlib.asynccontextmanager
    async def call(
        self,
        method: str,
        *,
        u: typing.Optional[str] = None,
        p: typing.Optional[str] = None,
        t: typing.Optional[str] = None,
        s: typing.Optional[str] = None,
        api_key: typing.Optional[str] = None,
        v: typing.Optional[str] = None,
        c: typing.Optional[str] = None,
        f: typing.Optional[SubsonicCallRequestF] = None,
        callback: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Mounted without the companion device-token middleware. Authentication
        comes from query parameters, one of: `apiKey=<deviceToken>`;
        `u` + `t` + `s` where `t = md5(deviceToken + s)`; or `u` + `p`
        (plain or `enc:<hex>`). The username is informational. Mixing
        mechanisms answers error code 43, missing credentials 10, wrong
        credentials 40, unknown method 70. API-level errors are returned
        with HTTP 200 inside the envelope.

        `f=json` returns `{"subsonic-response": {...}}`, `f=jsonp` wraps it in
        `callback(...)`, the default is XML. `stream`, `download` and
        `getCoverArt` write the media bytes directly (range-aware).

        Parameters
        ----------
        method : str
            Subsonic method name, with or without the `.view` suffix — for
            example `ping.view`, `getArtists.view`, `search3`, `stream`,
            `getCoverArt`. Implemented: ping, getLicense,
            getOpenSubsonicExtensions, getMusicFolders, getIndexes, getArtists,
            getArtist, getAlbum, getSong, getGenres, getAlbumList2,
            getRandomSongs, getSongsByGenre, getStarred2, search3, star, unstar,
            setRating, scrobble, getPlaylists, getPlaylist, createPlaylist,
            updatePlaylist, deletePlaylist, stream, download, getCoverArt,
            getLyricsBySongId, getUser, getScanStatus, startScan.

        u : typing.Optional[str]
            Username (any value).

        p : typing.Optional[str]
            Device token, plain or enc:<hex>.

        t : typing.Optional[str]
            `md5(deviceToken + s)` as lowercase hex.

        s : typing.Optional[str]
            Salt for `t`.

        api_key : typing.Optional[str]
            Device token (OpenSubsonic API key auth).

        v : typing.Optional[str]
            Client API version.

        c : typing.Optional[str]
            Client name.

        f : typing.Optional[SubsonicCallRequestF]

        callback : typing.Optional[str]
            JSONP callback name.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            Envelope (JSON, XML or JSONP) or media bytes
        """
        async with self._client_wrapper.httpx_client.stream(
            f"rest/{encode_path_param(method)}",
            method="GET",
            params={
                "u": u,
                "p": p,
                "t": t,
                "s": s,
                "apiKey": api_key,
                "v": v,
                "c": c,
                "f": f,
                "callback": callback,
            },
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

    @contextlib.asynccontextmanager
    async def call_post(
        self,
        method: str,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Same as the GET form (`formPost` extension); form fields are merged with the query string.

        Parameters
        ----------
        method : str
            Subsonic method name, with or without the `.view` suffix — for
            example `ping.view`, `getArtists.view`, `search3`, `stream`,
            `getCoverArt`. Implemented: ping, getLicense,
            getOpenSubsonicExtensions, getMusicFolders, getIndexes, getArtists,
            getArtist, getAlbum, getSong, getGenres, getAlbumList2,
            getRandomSongs, getSongsByGenre, getStarred2, search3, star, unstar,
            setRating, scrobble, getPlaylists, getPlaylist, createPlaylist,
            updatePlaylist, deletePlaylist, stream, download, getCoverArt,
            getLyricsBySongId, getUser, getScanStatus, startScan.

        request : typing.Dict[str, typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            Envelope (JSON, XML or JSONP) or media bytes
        """
        async with self._client_wrapper.httpx_client.stream(
            f"rest/{encode_path_param(method)}",
            method="POST",
            data=request,
            headers={
                "content-type": "application/x-www-form-urlencoded",
            },
            request_options=request_options,
            omit=OMIT,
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
