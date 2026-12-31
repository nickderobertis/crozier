

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawChangelogClient, RawChangelogClient
from .types.get_api_changelog_response import GetApiChangelogResponse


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

    def read_the_universal_changelog_feed(
        self,
        *,
        from_: typing.Optional[int] = None,
        to: typing.Optional[int] = None,
        app_id: typing.Optional[str] = None,
        type: typing.Optional[str] = None,
        category: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiChangelogResponse:
        """
        Every recorded change across all tracked apps, one row per change
        entry, newest snapshot first. Only snapshots flagged as having
        changes are read: label, accessibility and age-rating changes from
        syncs, label changes back-filled from the Internet Archive, and
        privacy-policy text changes flagged while
        `flag.notifications.types.policy_updates` was on. Wayback import
        attempts aren't changes, so the `wayback` type and the
        `wayback-attempt` category never match.

        The feed reads the newest `limit` × 8 of those snapshots (4,000 at
        most), filters their entries, then applies `offset` and `limit`. On
        a long history, `total` counts only the entries in those snapshots,
        and paging with `offset` stops there.

        Parameters
        ----------
        from_ : typing.Optional[int]
            Only snapshots taken at or after this time (Unix ms).

        to : typing.Optional[int]
            Only snapshots taken at or before this time (Unix ms).

        app_id : typing.Optional[str]
            Only this app's changes (Apple's numeric track ID). Ignored unless
            it contains only letters, digits, `_` and `-`.

        type : typing.Optional[str]
            Comma-separated entry types to include: `added`, `removed`,
            `modified`, `policy`, `wayback`. Other values are dropped, and if
            none are left, every type is returned.

        category : typing.Optional[str]
            Comma-separated entry categories to include: `privacy-label`,
            `privacy-policy`, `wayback-attempt`, `accessibility`. An entry
            with no `category` counts as `privacy-label`. Other values,
            `age-rating` included, are dropped, and if none are left, every
            category is returned.

        limit : typing.Optional[int]
            Page size. Larger values are treated as 500.

        offset : typing.Optional[int]
            Entries to skip from the start of the filtered list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiChangelogResponse
            One row per change entry, newest first.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.changelog.read_the_universal_changelog_feed(
            app_id="324684580",
            type="added,removed",
            category="accessibility",
        )
        """
        _response = self._raw_client.read_the_universal_changelog_feed(
            from_=from_,
            to=to,
            app_id=app_id,
            type=type,
            category=category,
            limit=limit,
            offset=offset,
            request_options=request_options,
        )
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

    async def read_the_universal_changelog_feed(
        self,
        *,
        from_: typing.Optional[int] = None,
        to: typing.Optional[int] = None,
        app_id: typing.Optional[str] = None,
        type: typing.Optional[str] = None,
        category: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiChangelogResponse:
        """
        Every recorded change across all tracked apps, one row per change
        entry, newest snapshot first. Only snapshots flagged as having
        changes are read: label, accessibility and age-rating changes from
        syncs, label changes back-filled from the Internet Archive, and
        privacy-policy text changes flagged while
        `flag.notifications.types.policy_updates` was on. Wayback import
        attempts aren't changes, so the `wayback` type and the
        `wayback-attempt` category never match.

        The feed reads the newest `limit` × 8 of those snapshots (4,000 at
        most), filters their entries, then applies `offset` and `limit`. On
        a long history, `total` counts only the entries in those snapshots,
        and paging with `offset` stops there.

        Parameters
        ----------
        from_ : typing.Optional[int]
            Only snapshots taken at or after this time (Unix ms).

        to : typing.Optional[int]
            Only snapshots taken at or before this time (Unix ms).

        app_id : typing.Optional[str]
            Only this app's changes (Apple's numeric track ID). Ignored unless
            it contains only letters, digits, `_` and `-`.

        type : typing.Optional[str]
            Comma-separated entry types to include: `added`, `removed`,
            `modified`, `policy`, `wayback`. Other values are dropped, and if
            none are left, every type is returned.

        category : typing.Optional[str]
            Comma-separated entry categories to include: `privacy-label`,
            `privacy-policy`, `wayback-attempt`, `accessibility`. An entry
            with no `category` counts as `privacy-label`. Other values,
            `age-rating` included, are dropped, and if none are left, every
            category is returned.

        limit : typing.Optional[int]
            Page size. Larger values are treated as 500.

        offset : typing.Optional[int]
            Entries to skip from the start of the filtered list.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiChangelogResponse
            One row per change entry, newest first.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.changelog.read_the_universal_changelog_feed(
                app_id="324684580",
                type="added,removed",
                category="accessibility",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_the_universal_changelog_feed(
            from_=from_,
            to=to,
            app_id=app_id,
            type=type,
            category=category,
            limit=limit,
            offset=offset,
            request_options=request_options,
        )
        return _response.data
