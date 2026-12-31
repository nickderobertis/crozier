

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.generic_success_response import GenericSuccessResponse
from ..types.git_hub_issues_response import GitHubIssuesResponse
from ..types.git_hub_stats_response import GitHubStatsResponse
from .raw_client import AsyncRawGitHubClient, RawGitHubClient
from .types.get_git_hub_issues_request_kind import GetGitHubIssuesRequestKind
from .types.get_git_hub_issues_request_status import GetGitHubIssuesRequestStatus


class GitHubClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawGitHubClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawGitHubClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawGitHubClient
        """
        return self._raw_client

    def get_git_hub_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> GitHubStatsResponse:
        """
        Fetch aggregated issue and pull-request statistics for the configured repository, as of the
        last sync. Served from the last synced snapshot, not live from GitHub — `syncedAt` tells you
        how fresh it is. Cached for 12 hours.

        This endpoint has no user session of its own: call it with an API key holding the
        `github:read` scope, or from a whitelisted first-party origin. A request with neither is
        rejected with `401`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GitHubStatsResponse
            GitHub stats fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.git_hub.get_git_hub_stats()
        """
        _response = self._raw_client.get_git_hub_stats(request_options=request_options)
        return _response.data

    def get_git_hub_issues(
        self,
        *,
        status: typing.Optional[GetGitHubIssuesRequestStatus] = None,
        kind: typing.Optional[GetGitHubIssuesRequestKind] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GitHubIssuesResponse:
        """
        Fetch paginated GitHub issues and pull requests with optional filters, from the last synced
        snapshot rather than live from GitHub. Ordered by most recently updated. Returns an empty
        page when no sync has run yet.

        Requires the `github:read` scope when called with an API key.

        Parameters
        ----------
        status : typing.Optional[GetGitHubIssuesRequestStatus]
            Derived at sync time — closed items and items labelled `done` map to `done`; items
            labelled `in-progress`, `in progress`, or `active` map to `in-progress`; everything else
            is `todo`.

        kind : typing.Optional[GetGitHubIssuesRequestKind]
            `all` is equivalent to omitting the filter.

        limit : typing.Optional[int]
            Items per page. Values above 50 are rejected with `400`.

        offset : typing.Optional[int]

        page : typing.Optional[int]
            1-based page index. An alternative to `offset`.

        page_size : typing.Optional[int]
            Alternative spelling of `limit`. Takes precedence over `limit` when both are sent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GitHubIssuesResponse
            GitHub issues fetched successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.git_hub.get_git_hub_issues()
        """
        _response = self._raw_client.get_git_hub_issues(
            status=status,
            kind=kind,
            limit=limit,
            offset=offset,
            page=page,
            page_size=page_size,
            request_options=request_options,
        )
        return _response.data

    def sync_git_hub_stats(self, *, request_options: typing.Optional[RequestOptions] = None) -> GenericSuccessResponse:
        """
        Manually triggers a GitHub sync. **Administrators only** — the caller's session email must
        match the configured `ADMIN_EMAIL`; an API key cannot reach this route.

        Incremental by default: only issues updated since the last sync are refetched. The run is
        guarded by a 10-minute Redis lock, so a concurrent attempt fails with `409` rather than
        double-syncing. The response is the updated sync record.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GenericSuccessResponse
            Manual GitHub sync completed successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.git_hub.sync_git_hub_stats()
        """
        _response = self._raw_client.sync_git_hub_stats(request_options=request_options)
        return _response.data


class AsyncGitHubClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawGitHubClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawGitHubClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawGitHubClient
        """
        return self._raw_client

    async def get_git_hub_stats(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GitHubStatsResponse:
        """
        Fetch aggregated issue and pull-request statistics for the configured repository, as of the
        last sync. Served from the last synced snapshot, not live from GitHub — `syncedAt` tells you
        how fresh it is. Cached for 12 hours.

        This endpoint has no user session of its own: call it with an API key holding the
        `github:read` scope, or from a whitelisted first-party origin. A request with neither is
        rejected with `401`.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GitHubStatsResponse
            GitHub stats fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.git_hub.get_git_hub_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_git_hub_stats(request_options=request_options)
        return _response.data

    async def get_git_hub_issues(
        self,
        *,
        status: typing.Optional[GetGitHubIssuesRequestStatus] = None,
        kind: typing.Optional[GetGitHubIssuesRequestKind] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GitHubIssuesResponse:
        """
        Fetch paginated GitHub issues and pull requests with optional filters, from the last synced
        snapshot rather than live from GitHub. Ordered by most recently updated. Returns an empty
        page when no sync has run yet.

        Requires the `github:read` scope when called with an API key.

        Parameters
        ----------
        status : typing.Optional[GetGitHubIssuesRequestStatus]
            Derived at sync time — closed items and items labelled `done` map to `done`; items
            labelled `in-progress`, `in progress`, or `active` map to `in-progress`; everything else
            is `todo`.

        kind : typing.Optional[GetGitHubIssuesRequestKind]
            `all` is equivalent to omitting the filter.

        limit : typing.Optional[int]
            Items per page. Values above 50 are rejected with `400`.

        offset : typing.Optional[int]

        page : typing.Optional[int]
            1-based page index. An alternative to `offset`.

        page_size : typing.Optional[int]
            Alternative spelling of `limit`. Takes precedence over `limit` when both are sent.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GitHubIssuesResponse
            GitHub issues fetched successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.git_hub.get_git_hub_issues()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_git_hub_issues(
            status=status,
            kind=kind,
            limit=limit,
            offset=offset,
            page=page,
            page_size=page_size,
            request_options=request_options,
        )
        return _response.data

    async def sync_git_hub_stats(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GenericSuccessResponse:
        """
        Manually triggers a GitHub sync. **Administrators only** — the caller's session email must
        match the configured `ADMIN_EMAIL`; an API key cannot reach this route.

        Incremental by default: only issues updated since the last sync are refetched. The run is
        guarded by a 10-minute Redis lock, so a concurrent attempt fails with `409` rather than
        double-syncing. The response is the updated sync record.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GenericSuccessResponse
            Manual GitHub sync completed successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.git_hub.sync_git_hub_stats()


        asyncio.run(main())
        """
        _response = await self._raw_client.sync_git_hub_stats(request_options=request_options)
        return _response.data
