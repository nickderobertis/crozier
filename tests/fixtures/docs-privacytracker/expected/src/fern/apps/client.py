

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAppsClient, RawAppsClient
from .types.get_api_apps_id_history_stats_response import GetApiAppsIdHistoryStatsResponse
from .types.get_api_apps_request_meta import GetApiAppsRequestMeta
from .types.get_api_apps_request_view import GetApiAppsRequestView
from .types.get_api_apps_response import GetApiAppsResponse
from .types.post_api_apps_id_import_history_response import PostApiAppsIdImportHistoryResponse


class AppsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAppsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAppsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAppsClient
        """
        return self._raw_client

    def list_tracked_apps(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        meta: typing.Optional[GetApiAppsRequestMeta] = None,
        view: typing.Optional[GetApiAppsRequestView] = None,
        devices: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiAppsResponse:
        """
        Without `limit`, returns the complete fleet as a bare JSON array —
        the legacy form, kept stable for existing consumers. Its response
        size grows linearly with the fleet (~0.7 KB per app), so for
        installs tracking more than ~1,000 apps prefer the paginated form:
        the presence of `limit` switches the response to an
        `{ apps, total, limit, offset }` envelope. Pages are ordered by app
        name (then id), so `offset` paging is deterministic across requests.

        Pass `devices` to restrict any list form to apps on particular
        devices. Without it the response always covers the whole library,
        whatever device is picked in the app's device menu.

        Parameters
        ----------
        limit : typing.Optional[int]
            Page size (1–500). Supplying this parameter opts into the
            paginated envelope response; values outside the range return 400.

        offset : typing.Optional[int]
            Row offset into the name-ordered fleet. Only meaningful together
            with `limit`. An offset past the end returns an empty page, not
            an error.

        meta : typing.Optional[GetApiAppsRequestMeta]
            With `meta=grid` (and `limit`), the envelope gains a `meta`
            object carrying the per-app side-band maps the apps grid
            renders — profile badges, user verdicts, pending-change
            breakdown, and device links — scoped to the returned page.

        view : typing.Optional[GetApiAppsRequestView]
            Returns the grouped privacy view used by dashboards.

        devices : typing.Optional[str]
            Restricts every list form — the bare array, the paginated
            envelope, and `view=grouped` — to apps on the given devices: a
            comma-separated list of device IDs, optionally including
            `unattached` for apps linked to no device, or `all`. In the
            envelope, `total` counts the restricted set and pages are drawn
            from it, so `offset` paging stays consistent. Opt-in: omitting it
            always returns the whole library. IDs that don't match a device
            are ignored; if nothing matches, the whole library is returned.
            See [Devices](/devices).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiAppsResponse
            Bare array of apps (no `limit`), or a pagination envelope
            (with `limit`).

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.apps.list_tracked_apps()
        """
        _response = self._raw_client.list_tracked_apps(
            limit=limit, offset=offset, meta=meta, view=view, devices=devices, request_options=request_options
        )
        return _response.data

    def delete_an_app(self, *, id: int, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Removes the app and its snapshots. Destructive — requires same-origin
        and (if configured) the admin token.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.apps.delete_an_app(
            id=1000000,
        )
        """
        _response = self._raw_client.delete_an_app(id=id, request_options=request_options)
        return _response.data

    def mark_an_apps_changes_acknowledged(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Resets `apps.changeCount` to 0 for this app.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.apps.mark_an_apps_changes_acknowledged(
            id=1000000,
        )
        """
        _response = self._raw_client.mark_an_apps_changes_acknowledged(id, request_options=request_options)
        return _response.data

    def import_wayback_history_for_one_app(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostApiAppsIdImportHistoryResponse:
        """
        Walks each calendar quarter from Q1 2021 (1 February 2021) forward and pulls the closest archive.org capture.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiAppsIdImportHistoryResponse
            Import complete.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.apps.import_wayback_history_for_one_app(
            id=1000000,
        )
        """
        _response = self._raw_client.import_wayback_history_for_one_app(id, request_options=request_options)
        return _response.data

    def purge_wayback_rows_for_one_app(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.apps.purge_wayback_rows_for_one_app(
            id=1000000,
        )
        """
        _response = self._raw_client.purge_wayback_rows_for_one_app(id, request_options=request_options)
        return _response.data

    def per_app_history_aggregates(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiAppsIdHistoryStatsResponse:
        """
        Returns timeline aggregate widgets — `categoryTrend` (added/removed
        per quarter) and `quarterly` (change-event counts for the sparkline).
        Calendar quarters are aligned to Q1 2021 (1 February 2021), the earliest era Apple's HTML carries privacy nutrition labels.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiAppsIdHistoryStatsResponse
            Aggregates for the app's timeline.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.apps.per_app_history_aggregates(
            id=1000000,
        )
        """
        _response = self._raw_client.per_app_history_aggregates(id, request_options=request_options)
        return _response.data


class AsyncAppsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAppsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAppsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAppsClient
        """
        return self._raw_client

    async def list_tracked_apps(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        meta: typing.Optional[GetApiAppsRequestMeta] = None,
        view: typing.Optional[GetApiAppsRequestView] = None,
        devices: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiAppsResponse:
        """
        Without `limit`, returns the complete fleet as a bare JSON array —
        the legacy form, kept stable for existing consumers. Its response
        size grows linearly with the fleet (~0.7 KB per app), so for
        installs tracking more than ~1,000 apps prefer the paginated form:
        the presence of `limit` switches the response to an
        `{ apps, total, limit, offset }` envelope. Pages are ordered by app
        name (then id), so `offset` paging is deterministic across requests.

        Pass `devices` to restrict any list form to apps on particular
        devices. Without it the response always covers the whole library,
        whatever device is picked in the app's device menu.

        Parameters
        ----------
        limit : typing.Optional[int]
            Page size (1–500). Supplying this parameter opts into the
            paginated envelope response; values outside the range return 400.

        offset : typing.Optional[int]
            Row offset into the name-ordered fleet. Only meaningful together
            with `limit`. An offset past the end returns an empty page, not
            an error.

        meta : typing.Optional[GetApiAppsRequestMeta]
            With `meta=grid` (and `limit`), the envelope gains a `meta`
            object carrying the per-app side-band maps the apps grid
            renders — profile badges, user verdicts, pending-change
            breakdown, and device links — scoped to the returned page.

        view : typing.Optional[GetApiAppsRequestView]
            Returns the grouped privacy view used by dashboards.

        devices : typing.Optional[str]
            Restricts every list form — the bare array, the paginated
            envelope, and `view=grouped` — to apps on the given devices: a
            comma-separated list of device IDs, optionally including
            `unattached` for apps linked to no device, or `all`. In the
            envelope, `total` counts the restricted set and pages are drawn
            from it, so `offset` paging stays consistent. Opt-in: omitting it
            always returns the whole library. IDs that don't match a device
            are ignored; if nothing matches, the whole library is returned.
            See [Devices](/devices).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiAppsResponse
            Bare array of apps (no `limit`), or a pagination envelope
            (with `limit`).

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.apps.list_tracked_apps()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_tracked_apps(
            limit=limit, offset=offset, meta=meta, view=view, devices=devices, request_options=request_options
        )
        return _response.data

    async def delete_an_app(self, *, id: int, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Removes the app and its snapshots. Destructive — requires same-origin
        and (if configured) the admin token.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.apps.delete_an_app(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_an_app(id=id, request_options=request_options)
        return _response.data

    async def mark_an_apps_changes_acknowledged(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Resets `apps.changeCount` to 0 for this app.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.apps.mark_an_apps_changes_acknowledged(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.mark_an_apps_changes_acknowledged(id, request_options=request_options)
        return _response.data

    async def import_wayback_history_for_one_app(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostApiAppsIdImportHistoryResponse:
        """
        Walks each calendar quarter from Q1 2021 (1 February 2021) forward and pulls the closest archive.org capture.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiAppsIdImportHistoryResponse
            Import complete.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.apps.import_wayback_history_for_one_app(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.import_wayback_history_for_one_app(id, request_options=request_options)
        return _response.data

    async def purge_wayback_rows_for_one_app(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.apps.purge_wayback_rows_for_one_app(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.purge_wayback_rows_for_one_app(id, request_options=request_options)
        return _response.data

    async def per_app_history_aggregates(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiAppsIdHistoryStatsResponse:
        """
        Returns timeline aggregate widgets — `categoryTrend` (added/removed
        per quarter) and `quarterly` (change-event counts for the sparkline).
        Calendar quarters are aligned to Q1 2021 (1 February 2021), the earliest era Apple's HTML carries privacy nutrition labels.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiAppsIdHistoryStatsResponse
            Aggregates for the app's timeline.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.apps.per_app_history_aggregates(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.per_app_history_aggregates(id, request_options=request_options)
        return _response.data
