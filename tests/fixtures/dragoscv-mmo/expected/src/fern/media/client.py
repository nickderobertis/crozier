

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.library_index import LibraryIndex
from ..types.media_etag import MediaEtag
from ..types.media_home import MediaHome
from ..types.media_kind import MediaKind
from ..types.media_search_page import MediaSearchPage
from ..types.media_status import MediaStatus
from ..types.media_title_response import MediaTitleResponse
from ..types.progress_list import ProgressList
from ..types.provider_catalog import ProviderCatalog
from .raw_client import AsyncRawMediaClient, RawMediaClient
from .types.media_home_request_force import MediaHomeRequestForce
from .types.media_list_plays_response import MediaListPlaysResponse
from .types.media_put_progress_request_body import MediaPutProgressRequestBody
from .types.media_put_progress_response import MediaPutProgressResponse
from .types.media_record_play_response import MediaRecordPlayResponse


OMIT = typing.cast(typing.Any, ...)


class MediaClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMediaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMediaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMediaClient
        """
        return self._raw_client

    def status(self, *, request_options: typing.Optional[RequestOptions] = None) -> MediaStatus:
        """
        Configured API keys (booleans only), region/language, revision counters, server identity and push-sync state. Requires the device token — unlike `/video/probe` it reveals configuration and library size.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaStatus
            Status

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.media.status()
        """
        _response = self._raw_client.status(request_options=request_options)
        return _response.data

    def etag(self, *, request_options: typing.Optional[RequestOptions] = None) -> MediaEtag:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaEtag
            Revision counters

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.media.etag()
        """
        _response = self._raw_client.etag(request_options=request_options)
        return _response.data

    def library(
        self, *, since: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryIndex:
        """
        Without `since` (or with a stale/future value) the response is the full index (`full: true`).
        With `since=<libraryEtag>` from a previous call only rows written after that etag are returned,
        plus the `removed` file ids (tombstones). `serverFileId` is the id `/video/direct/{fileId}` expects.

        Parameters
        ----------
        since : typing.Optional[int]
            Previously seen libraryEtag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryIndex
            Library index

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.media.library()
        """
        _response = self._raw_client.library(since=since, request_options=request_options)
        return _response.data

    def providers(
        self, *, region: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ProviderCatalog:
        """
        Parameters
        ----------
        region : typing.Optional[str]
            ISO 3166-1 alpha-2; defaults to the server region.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderCatalog
            Provider catalog merged with launch data

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.media.providers()
        """
        _response = self._raw_client.providers(region=region, request_options=request_options)
        return _response.data

    def home(
        self,
        *,
        profile: typing.Optional[str] = None,
        region: typing.Optional[str] = None,
        providers: typing.Optional[str] = None,
        force: typing.Optional[MediaHomeRequestForce] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MediaHome:
        """
        Empty `rows` (no error) when `TMDB_API_KEY` is not configured.

        Parameters
        ----------
        profile : typing.Optional[str]

        region : typing.Optional[str]

        providers : typing.Optional[str]
            Comma-separated TMDB provider ids the user subscribes to.

        force : typing.Optional[MediaHomeRequestForce]
            Bypass the 24 h rows cache.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaHome
            Home rows

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.media.home()
        """
        _response = self._raw_client.home(
            profile=profile, region=region, providers=providers, force=force, request_options=request_options
        )
        return _response.data

    def title(
        self,
        kind: MediaKind,
        tmdb_id: int,
        *,
        region: typing.Optional[str] = None,
        profile: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MediaTitleResponse:
        """
        Parameters
        ----------
        kind : MediaKind

        tmdb_id : int

        region : typing.Optional[str]

        profile : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaTitleResponse
            Title

        Examples
        --------
        from fern import FernApi, MediaKind

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.media.title(
            kind=MediaKind.MOVIE,
            tmdb_id=1,
        )
        """
        _response = self._raw_client.title(
            kind, tmdb_id, region=region, profile=profile, request_options=request_options
        )
        return _response.data

    def search(
        self, *, q: str, page: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> MediaSearchPage:
        """
        Parameters
        ----------
        q : str

        page : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaSearchPage
            Search page

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.media.search(
            q="q",
        )
        """
        _response = self._raw_client.search(q=q, page=page, request_options=request_options)
        return _response.data

    def get_progress(
        self,
        *,
        profile: str,
        kind: typing.Optional[MediaKind] = None,
        tmdb_id: typing.Optional[int] = None,
        since: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProgressList:
        """
        `since` is a revision watermark (from `revision` in any media response): only rows written after it are returned — the web → TV direction of progress sync.

        Parameters
        ----------
        profile : str

        kind : typing.Optional[MediaKind]

        tmdb_id : typing.Optional[int]

        since : typing.Optional[int]
            Revision watermark.

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProgressList
            Progress entries

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.media.get_progress(
            profile="profile",
        )
        """
        _response = self._raw_client.get_progress(
            profile=profile, kind=kind, tmdb_id=tmdb_id, since=since, limit=limit, request_options=request_options
        )
        return _response.data

    def put_progress(
        self,
        *,
        request: MediaPutProgressRequestBody,
        profile: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MediaPutProgressResponse:
        """
        Body is one `ProgressInput` or an array of 1..500. `completed` is derived at ≥ 90 % when omitted.
        Older `updatedAt` than the stored row is ignored (last-write-wins). Every write bumps `revision`
        and schedules a debounced push to the web app (`POST {webAppUrl}/api/media/sync`).

        Parameters
        ----------
        request : MediaPutProgressRequestBody

        profile : typing.Optional[str]
            Fallback profileId for entries without one.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaPutProgressResponse
            Stored entry (single) or entries (batch) plus the new revision

        Examples
        --------
        from fern import FernApi, MediaKind, ProgressInput

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.media.put_progress(
            request=ProgressInput(
                kind=MediaKind.MOVIE,
                tmdb_id=1,
                position_sec=1.1,
            ),
        )
        """
        _response = self._raw_client.put_progress(request=request, profile=profile, request_options=request_options)
        return _response.data

    def list_plays(
        self,
        *,
        profile: str,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MediaListPlaysResponse:
        """
        Parameters
        ----------
        profile : str

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaListPlaysResponse
            Plays, newest first

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.media.list_plays(
            profile="profile",
        )
        """
        _response = self._raw_client.list_plays(profile=profile, limit=limit, request_options=request_options)
        return _response.data

    def record_play(
        self,
        *,
        track_key: str,
        profile: typing.Optional[str] = None,
        profile_id: typing.Optional[str] = OMIT,
        duration_sec: typing.Optional[float] = OMIT,
        completed: typing.Optional[bool] = OMIT,
        played_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MediaRecordPlayResponse:
        """
        Parameters
        ----------
        track_key : str

        profile : typing.Optional[str]
            Fallback profileId.

        profile_id : typing.Optional[str]

        duration_sec : typing.Optional[float]

        completed : typing.Optional[bool]

        played_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaRecordPlayResponse
            Stored play

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.media.record_play(
            track_key="trackKey",
        )
        """
        _response = self._raw_client.record_play(
            track_key=track_key,
            profile=profile,
            profile_id=profile_id,
            duration_sec=duration_sec,
            completed=completed,
            played_at=played_at,
            request_options=request_options,
        )
        return _response.data


class AsyncMediaClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMediaClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMediaClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMediaClient
        """
        return self._raw_client

    async def status(self, *, request_options: typing.Optional[RequestOptions] = None) -> MediaStatus:
        """
        Configured API keys (booleans only), region/language, revision counters, server identity and push-sync state. Requires the device token — unlike `/video/probe` it reveals configuration and library size.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaStatus
            Status

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.media.status()


        asyncio.run(main())
        """
        _response = await self._raw_client.status(request_options=request_options)
        return _response.data

    async def etag(self, *, request_options: typing.Optional[RequestOptions] = None) -> MediaEtag:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaEtag
            Revision counters

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.media.etag()


        asyncio.run(main())
        """
        _response = await self._raw_client.etag(request_options=request_options)
        return _response.data

    async def library(
        self, *, since: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> LibraryIndex:
        """
        Without `since` (or with a stale/future value) the response is the full index (`full: true`).
        With `since=<libraryEtag>` from a previous call only rows written after that etag are returned,
        plus the `removed` file ids (tombstones). `serverFileId` is the id `/video/direct/{fileId}` expects.

        Parameters
        ----------
        since : typing.Optional[int]
            Previously seen libraryEtag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LibraryIndex
            Library index

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.media.library()


        asyncio.run(main())
        """
        _response = await self._raw_client.library(since=since, request_options=request_options)
        return _response.data

    async def providers(
        self, *, region: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ProviderCatalog:
        """
        Parameters
        ----------
        region : typing.Optional[str]
            ISO 3166-1 alpha-2; defaults to the server region.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderCatalog
            Provider catalog merged with launch data

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.media.providers()


        asyncio.run(main())
        """
        _response = await self._raw_client.providers(region=region, request_options=request_options)
        return _response.data

    async def home(
        self,
        *,
        profile: typing.Optional[str] = None,
        region: typing.Optional[str] = None,
        providers: typing.Optional[str] = None,
        force: typing.Optional[MediaHomeRequestForce] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MediaHome:
        """
        Empty `rows` (no error) when `TMDB_API_KEY` is not configured.

        Parameters
        ----------
        profile : typing.Optional[str]

        region : typing.Optional[str]

        providers : typing.Optional[str]
            Comma-separated TMDB provider ids the user subscribes to.

        force : typing.Optional[MediaHomeRequestForce]
            Bypass the 24 h rows cache.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaHome
            Home rows

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.media.home()


        asyncio.run(main())
        """
        _response = await self._raw_client.home(
            profile=profile, region=region, providers=providers, force=force, request_options=request_options
        )
        return _response.data

    async def title(
        self,
        kind: MediaKind,
        tmdb_id: int,
        *,
        region: typing.Optional[str] = None,
        profile: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MediaTitleResponse:
        """
        Parameters
        ----------
        kind : MediaKind

        tmdb_id : int

        region : typing.Optional[str]

        profile : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaTitleResponse
            Title

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, MediaKind

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.media.title(
                kind=MediaKind.MOVIE,
                tmdb_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.title(
            kind, tmdb_id, region=region, profile=profile, request_options=request_options
        )
        return _response.data

    async def search(
        self, *, q: str, page: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> MediaSearchPage:
        """
        Parameters
        ----------
        q : str

        page : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaSearchPage
            Search page

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.media.search(
                q="q",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.search(q=q, page=page, request_options=request_options)
        return _response.data

    async def get_progress(
        self,
        *,
        profile: str,
        kind: typing.Optional[MediaKind] = None,
        tmdb_id: typing.Optional[int] = None,
        since: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProgressList:
        """
        `since` is a revision watermark (from `revision` in any media response): only rows written after it are returned — the web → TV direction of progress sync.

        Parameters
        ----------
        profile : str

        kind : typing.Optional[MediaKind]

        tmdb_id : typing.Optional[int]

        since : typing.Optional[int]
            Revision watermark.

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProgressList
            Progress entries

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.media.get_progress(
                profile="profile",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_progress(
            profile=profile, kind=kind, tmdb_id=tmdb_id, since=since, limit=limit, request_options=request_options
        )
        return _response.data

    async def put_progress(
        self,
        *,
        request: MediaPutProgressRequestBody,
        profile: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MediaPutProgressResponse:
        """
        Body is one `ProgressInput` or an array of 1..500. `completed` is derived at ≥ 90 % when omitted.
        Older `updatedAt` than the stored row is ignored (last-write-wins). Every write bumps `revision`
        and schedules a debounced push to the web app (`POST {webAppUrl}/api/media/sync`).

        Parameters
        ----------
        request : MediaPutProgressRequestBody

        profile : typing.Optional[str]
            Fallback profileId for entries without one.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaPutProgressResponse
            Stored entry (single) or entries (batch) plus the new revision

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, MediaKind, ProgressInput

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.media.put_progress(
                request=ProgressInput(
                    kind=MediaKind.MOVIE,
                    tmdb_id=1,
                    position_sec=1.1,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_progress(
            request=request, profile=profile, request_options=request_options
        )
        return _response.data

    async def list_plays(
        self,
        *,
        profile: str,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MediaListPlaysResponse:
        """
        Parameters
        ----------
        profile : str

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaListPlaysResponse
            Plays, newest first

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.media.list_plays(
                profile="profile",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_plays(profile=profile, limit=limit, request_options=request_options)
        return _response.data

    async def record_play(
        self,
        *,
        track_key: str,
        profile: typing.Optional[str] = None,
        profile_id: typing.Optional[str] = OMIT,
        duration_sec: typing.Optional[float] = OMIT,
        completed: typing.Optional[bool] = OMIT,
        played_at: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MediaRecordPlayResponse:
        """
        Parameters
        ----------
        track_key : str

        profile : typing.Optional[str]
            Fallback profileId.

        profile_id : typing.Optional[str]

        duration_sec : typing.Optional[float]

        completed : typing.Optional[bool]

        played_at : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MediaRecordPlayResponse
            Stored play

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.media.record_play(
                track_key="trackKey",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.record_play(
            track_key=track_key,
            profile=profile,
            profile_id=profile_id,
            duration_sec=duration_sec,
            completed=completed,
            played_at=played_at,
            request_options=request_options,
        )
        return _response.data
