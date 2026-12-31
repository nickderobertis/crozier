

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.changelog_entry_response import ChangelogEntryResponse
from ..types.changelog_list_response import ChangelogListResponse
from ..types.changelog_stats_response import ChangelogStatsResponse
from .raw_client import AsyncRawChangelogClient, RawChangelogClient
from .types.get_changelog_entries_request_type import GetChangelogEntriesRequestType


class ChangelogClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawChangelogClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawChangelogClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawChangelogClient
        """
        return self._raw_client

    def get_changelog_entries(
        self,
        *,
        type: typing.Optional[GetChangelogEntriesRequestType] = None,
        tag: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ChangelogListResponse:
        """
        Fetch published changelog entries, newest first, with optional filtering and pagination.

        This endpoint has no user session of its own: call it with an API key holding the
        `changelog:read` scope, or from a whitelisted first-party origin. A request with neither is
        rejected with `401`.

        Results are cached per query for `CHANGELOG_CACHE_TTL_SECONDS` (default 30 days) and busted
        whenever an admin writes an entry.

        Parameters
        ----------
        type : typing.Optional[GetChangelogEntriesRequestType]
            Filter entries by release type.

        tag : typing.Optional[str]
            Return only entries carrying this tag.

        search : typing.Optional[str]
            Case-insensitive substring match against the entry title and summary.

        limit : typing.Optional[int]
            Items per page. Values above 50 are rejected with `400`.

        offset : typing.Optional[int]
            Number of items to skip. Redundant with `page` — `page` wins if both are sent.

        page : typing.Optional[int]
            1-based page index. An alternative to `offset`.

        page_size : typing.Optional[int]
            Alternative spelling of `limit`. Takes precedence over `limit` when both are sent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChangelogListResponse
            Changelog entries fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.changelog.get_changelog_entries()
        """
        _response = self._raw_client.get_changelog_entries(
            type=type,
            tag=tag,
            search=search,
            limit=limit,
            offset=offset,
            page=page,
            page_size=page_size,
            request_options=request_options,
        )
        return _response.data

    def get_changelog_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> ChangelogStatsResponse:
        """
        Aggregated release counts by type, the latest published release, and contributor totals
        derived from the pull-request references recorded on each entry.

        Requires the `changelog:read` scope when called with an API key.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChangelogStatsResponse
            Changelog stats fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.changelog.get_changelog_stats()
        """
        _response = self._raw_client.get_changelog_stats(request_options=request_options)
        return _response.data

    def get_changelog_entry_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ChangelogEntryResponse:
        """
        Fetch a single changelog entry by its id. Requires the `changelog:read` scope when called
        with an API key.

        Parameters
        ----------
        id : str
            The changelog entry id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChangelogEntryResponse
            Changelog entry fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.changelog.get_changelog_entry_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_changelog_entry_by_id(id, request_options=request_options)
        return _response.data


class AsyncChangelogClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawChangelogClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawChangelogClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawChangelogClient
        """
        return self._raw_client

    async def get_changelog_entries(
        self,
        *,
        type: typing.Optional[GetChangelogEntriesRequestType] = None,
        tag: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ChangelogListResponse:
        """
        Fetch published changelog entries, newest first, with optional filtering and pagination.

        This endpoint has no user session of its own: call it with an API key holding the
        `changelog:read` scope, or from a whitelisted first-party origin. A request with neither is
        rejected with `401`.

        Results are cached per query for `CHANGELOG_CACHE_TTL_SECONDS` (default 30 days) and busted
        whenever an admin writes an entry.

        Parameters
        ----------
        type : typing.Optional[GetChangelogEntriesRequestType]
            Filter entries by release type.

        tag : typing.Optional[str]
            Return only entries carrying this tag.

        search : typing.Optional[str]
            Case-insensitive substring match against the entry title and summary.

        limit : typing.Optional[int]
            Items per page. Values above 50 are rejected with `400`.

        offset : typing.Optional[int]
            Number of items to skip. Redundant with `page` — `page` wins if both are sent.

        page : typing.Optional[int]
            1-based page index. An alternative to `offset`.

        page_size : typing.Optional[int]
            Alternative spelling of `limit`. Takes precedence over `limit` when both are sent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChangelogListResponse
            Changelog entries fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.changelog.get_changelog_entries()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_changelog_entries(
            type=type,
            tag=tag,
            search=search,
            limit=limit,
            offset=offset,
            page=page,
            page_size=page_size,
            request_options=request_options,
        )
        return _response.data

    async def get_changelog_stats(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ChangelogStatsResponse:
        """
        Aggregated release counts by type, the latest published release, and contributor totals
        derived from the pull-request references recorded on each entry.

        Requires the `changelog:read` scope when called with an API key.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChangelogStatsResponse
            Changelog stats fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.changelog.get_changelog_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_changelog_stats(request_options=request_options)
        return _response.data

    async def get_changelog_entry_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ChangelogEntryResponse:
        """
        Fetch a single changelog entry by its id. Requires the `changelog:read` scope when called
        with an API key.

        Parameters
        ----------
        id : str
            The changelog entry id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ChangelogEntryResponse
            Changelog entry fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.changelog.get_changelog_entry_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_changelog_entry_by_id(id, request_options=request_options)
        return _response.data
