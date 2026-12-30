

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawSubsonicClient, RawSubsonicClient
from .types.subsonic_call_request_f import SubsonicCallRequestF


OMIT = typing.cast(typing.Any, ...)


class SubsonicClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSubsonicClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSubsonicClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSubsonicClient
        """
        return self._raw_client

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
    ) -> typing.Iterator[bytes]:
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
        typing.Iterator[bytes]
            Envelope (JSON, XML or JSONP) or media bytes
        """
        with self._raw_client.call(
            method,
            u=u,
            p=p,
            t=t,
            s=s,
            api_key=api_key,
            v=v,
            c=c,
            f=f,
            callback=callback,
            request_options=request_options,
        ) as r:
            yield from r.data

    def call_post(
        self,
        method: str,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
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
        typing.Iterator[bytes]
            Envelope (JSON, XML or JSONP) or media bytes
        """
        with self._raw_client.call_post(method, request=request, request_options=request_options) as r:
            yield from r.data


class AsyncSubsonicClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSubsonicClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSubsonicClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSubsonicClient
        """
        return self._raw_client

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
    ) -> typing.AsyncIterator[bytes]:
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
        typing.AsyncIterator[bytes]
            Envelope (JSON, XML or JSONP) or media bytes
        """
        async with self._raw_client.call(
            method,
            u=u,
            p=p,
            t=t,
            s=s,
            api_key=api_key,
            v=v,
            c=c,
            f=f,
            callback=callback,
            request_options=request_options,
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def call_post(
        self,
        method: str,
        *,
        request: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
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
        typing.AsyncIterator[bytes]
            Envelope (JSON, XML or JSONP) or media bytes
        """
        async with self._raw_client.call_post(method, request=request, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk
