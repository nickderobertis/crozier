

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.hash_compare_response import HashCompareResponse
from ..types.restore_preview_response import RestorePreviewResponse
from ..types.restore_report_response import RestoreReportResponse
from ..types.snapshot_response import SnapshotResponse
from ..types.snapshots_status_response import SnapshotsStatusResponse
from .raw_client import AsyncRawSnapshotsClient, RawSnapshotsClient


OMIT = typing.cast(typing.Any, ...)


class SnapshotsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSnapshotsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSnapshotsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSnapshotsClient
        """
        return self._raw_client

    def list_snapshots(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SnapshotResponse]:
        """
        Return all snapshots ordered by creation date (newest first).

        Each row is enriched with manifest resource counts and an
        ``is_compatible`` flag (``false`` when the snapshot schema version is
        newer than the live DB — restore would require a downgrade, which is
        unsupported).

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SnapshotResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.snapshots.list_snapshots()
        """
        _response = self._raw_client.list_snapshots(request_options=request_options)
        return _response.data

    def create_snapshot(
        self, *, label: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> SnapshotResponse:
        """
        Create a manual snapshot snapshot.

        Authentication is required.  Returns the new snapshot record.

        Parameters
        ----------
        label : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SnapshotResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.snapshots.create_snapshot()
        """
        _response = self._raw_client.create_snapshot(label=label, request_options=request_options)
        return _response.data

    def snapshots_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> SnapshotsStatusResponse:
        """
        Return the currently-running restore or snapshot job, if any.

        ``active_job`` is ``null`` when no job is in progress.

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SnapshotsStatusResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.snapshots.snapshots_status()
        """
        _response = self._raw_client.snapshots_status(request_options=request_options)
        return _response.data

    def delete_snapshot(self, snapshot_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a snapshot and its snapshot files.

        Any snapshot may be deleted, including the most recent DAILY / WEEKLY /
        MONTHLY one — the GFS scheduler will simply create a fresh snapshot for
        the current period on its next pass.

        Authentication is required.

        Parameters
        ----------
        snapshot_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.snapshots.delete_snapshot(
            snapshot_id=1,
        )
        """
        _response = self._raw_client.delete_snapshot(snapshot_id, request_options=request_options)
        return _response.data

    def rename_snapshot(
        self,
        snapshot_id: int,
        *,
        label: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SnapshotResponse:
        """
        Update the label of a snapshot.

        Authentication is required.  Works for all snapshot kinds.

        Parameters
        ----------
        snapshot_id : int

        label : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SnapshotResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.snapshots.rename_snapshot(
            snapshot_id=1,
        )
        """
        _response = self._raw_client.rename_snapshot(snapshot_id, label=label, request_options=request_options)
        return _response.data

    def preview_full_restore(
        self, snapshot_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RestorePreviewResponse:
        """
        Return a dry-run preview of a full restore.

        No data is written.  The response includes a summary of what would
        change and per-resource diff entries (capped at 200).

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        snapshot_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RestorePreviewResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.snapshots.preview_full_restore(
            snapshot_id=1,
        )
        """
        _response = self._raw_client.preview_full_restore(snapshot_id, request_options=request_options)
        return _response.data

    def preview_resource_restore(
        self,
        snapshot_id: int,
        resource_type: str,
        resource_id: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RestorePreviewResponse:
        """
        Return a dry-run preview of a single-resource restore.

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        snapshot_id : int

        resource_type : str

        resource_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RestorePreviewResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.snapshots.preview_resource_restore(
            snapshot_id=1,
            resource_type="picture",
            resource_id=1,
        )
        """
        _response = self._raw_client.preview_resource_restore(
            snapshot_id, resource_type, resource_id, request_options=request_options
        )
        return _response.data

    def preview_batch_restore(
        self,
        snapshot_id: int,
        *,
        resources: typing.Sequence[typing.Dict[str, typing.Any]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RestorePreviewResponse:
        """
        Return a dry-run preview for a batch of resources.

        Body: ``{"resources": [{"type": "picture", "id": 42}, …]}``

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        snapshot_id : int

        resources : typing.Sequence[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RestorePreviewResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.snapshots.preview_batch_restore(
            snapshot_id=1,
            resources=[{"key": "value"}],
        )
        """
        _response = self._raw_client.preview_batch_restore(
            snapshot_id, resources=resources, request_options=request_options
        )
        return _response.data

    def restore_snapshot(
        self,
        snapshot_id: int,
        *,
        dry_run: typing.Optional[bool] = OMIT,
        allow_without_safety: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RestoreReportResponse:
        """
        Replace the live database with the given snapshot snapshot.

        Authentication is required.  Returns a summary of the restore.

        Body params:
            - ``dry_run``: skip the actual swap; return what the restore
              would do.
            - ``allow_without_safety``: proceed even if the pre-restore
              safety snapshot fails. The safety snapshot is the only
              rollback path; the default (False) refuses the restore with
              412 rather than silently leave the user with no recovery
              point.

        Parameters
        ----------
        snapshot_id : int

        dry_run : typing.Optional[bool]

        allow_without_safety : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RestoreReportResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.snapshots.restore_snapshot(
            snapshot_id=1,
        )
        """
        _response = self._raw_client.restore_snapshot(
            snapshot_id, dry_run=dry_run, allow_without_safety=allow_without_safety, request_options=request_options
        )
        return _response.data

    def restore_batch(
        self,
        snapshot_id: int,
        *,
        resources: typing.Sequence[typing.Dict[str, typing.Any]],
        confirm_restore_dependencies: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RestoreReportResponse:
        """
        Restore a batch of resources from a snapshot in one operation.

        Body: ``{"resources": [{"type": "picture", "id": 42}, …],
                  "confirm_restore_dependencies": false}``

        If any item references parents (Character / PictureSet / Project)
        that have since been deleted from live, the response is HTTP 409
        with body ``{"code": "missing_dependencies", "missing": {...}}``
        and nothing is written. Retry with
        ``confirm_restore_dependencies: true`` to also restore the missing
        parents from the snapshot first.

        Authentication is required.  Returns a combined RestoreReport.

        Parameters
        ----------
        snapshot_id : int

        resources : typing.Sequence[typing.Dict[str, typing.Any]]

        confirm_restore_dependencies : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RestoreReportResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.snapshots.restore_batch(
            snapshot_id=1,
            resources=[{"key": "value"}],
        )
        """
        _response = self._raw_client.restore_batch(
            snapshot_id,
            resources=resources,
            confirm_restore_dependencies=confirm_restore_dependencies,
            request_options=request_options,
        )
        return _response.data

    def hash_compare(
        self,
        snapshot_id: int,
        *,
        picture_ids: typing.Sequence[int],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HashCompareResponse:
        """
        Compare live metadata_hash values against a snapshot snapshot.

        For each requested picture ID, compares the ``metadata_hash`` stored
        in the live DB against the value in the snapshot.  A NULL hash on
        either side means "potentially changed" (conservative).

        Body: ``{"picture_ids": [42, 43, …]}``

        Returns:
            ``{"identical_ids": [...], "changed_ids": [...]}``

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        snapshot_id : int

        picture_ids : typing.Sequence[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HashCompareResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.snapshots.hash_compare(
            snapshot_id=1,
            picture_ids=[1],
        )
        """
        _response = self._raw_client.hash_compare(snapshot_id, picture_ids=picture_ids, request_options=request_options)
        return _response.data

    def restore_resource(
        self,
        snapshot_id: int,
        resource_type: str,
        resource_id: int,
        *,
        confirm_restore_dependencies: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RestoreReportResponse:
        """
        Restore a single resource from a snapshot snapshot.

        ``resource_type`` must be one of ``picture``, ``picture_set``,
        ``project``, or ``character``.

        If the snapshot rows reference parents (Character / PictureSet /
        Project) that have since been deleted from live, the response
        is HTTP 409 with body ``{"code": "missing_dependencies",
        "missing": {...}}`` and nothing is written. Retry with
        ``confirm_restore_dependencies: true`` to also restore the missing
        parents from the snapshot first.

        Authentication is required.

        Parameters
        ----------
        snapshot_id : int

        resource_type : str

        resource_id : int

        confirm_restore_dependencies : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RestoreReportResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.snapshots.restore_resource(
            snapshot_id=1,
            resource_type="picture",
            resource_id=1,
        )
        """
        _response = self._raw_client.restore_resource(
            snapshot_id,
            resource_type,
            resource_id,
            confirm_restore_dependencies=confirm_restore_dependencies,
            request_options=request_options,
        )
        return _response.data


class AsyncSnapshotsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSnapshotsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSnapshotsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSnapshotsClient
        """
        return self._raw_client

    async def list_snapshots(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SnapshotResponse]:
        """
        Return all snapshots ordered by creation date (newest first).

        Each row is enriched with manifest resource counts and an
        ``is_compatible`` flag (``false`` when the snapshot schema version is
        newer than the live DB — restore would require a downgrade, which is
        unsupported).

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SnapshotResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.snapshots.list_snapshots()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_snapshots(request_options=request_options)
        return _response.data

    async def create_snapshot(
        self, *, label: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> SnapshotResponse:
        """
        Create a manual snapshot snapshot.

        Authentication is required.  Returns the new snapshot record.

        Parameters
        ----------
        label : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SnapshotResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.snapshots.create_snapshot()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_snapshot(label=label, request_options=request_options)
        return _response.data

    async def snapshots_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SnapshotsStatusResponse:
        """
        Return the currently-running restore or snapshot job, if any.

        ``active_job`` is ``null`` when no job is in progress.

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SnapshotsStatusResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.snapshots.snapshots_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.snapshots_status(request_options=request_options)
        return _response.data

    async def delete_snapshot(
        self, snapshot_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a snapshot and its snapshot files.

        Any snapshot may be deleted, including the most recent DAILY / WEEKLY /
        MONTHLY one — the GFS scheduler will simply create a fresh snapshot for
        the current period on its next pass.

        Authentication is required.

        Parameters
        ----------
        snapshot_id : int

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.snapshots.delete_snapshot(
                snapshot_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_snapshot(snapshot_id, request_options=request_options)
        return _response.data

    async def rename_snapshot(
        self,
        snapshot_id: int,
        *,
        label: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SnapshotResponse:
        """
        Update the label of a snapshot.

        Authentication is required.  Works for all snapshot kinds.

        Parameters
        ----------
        snapshot_id : int

        label : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SnapshotResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.snapshots.rename_snapshot(
                snapshot_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rename_snapshot(snapshot_id, label=label, request_options=request_options)
        return _response.data

    async def preview_full_restore(
        self, snapshot_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RestorePreviewResponse:
        """
        Return a dry-run preview of a full restore.

        No data is written.  The response includes a summary of what would
        change and per-resource diff entries (capped at 200).

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        snapshot_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RestorePreviewResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.snapshots.preview_full_restore(
                snapshot_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.preview_full_restore(snapshot_id, request_options=request_options)
        return _response.data

    async def preview_resource_restore(
        self,
        snapshot_id: int,
        resource_type: str,
        resource_id: int,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RestorePreviewResponse:
        """
        Return a dry-run preview of a single-resource restore.

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        snapshot_id : int

        resource_type : str

        resource_id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RestorePreviewResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.snapshots.preview_resource_restore(
                snapshot_id=1,
                resource_type="picture",
                resource_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.preview_resource_restore(
            snapshot_id, resource_type, resource_id, request_options=request_options
        )
        return _response.data

    async def preview_batch_restore(
        self,
        snapshot_id: int,
        *,
        resources: typing.Sequence[typing.Dict[str, typing.Any]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RestorePreviewResponse:
        """
        Return a dry-run preview for a batch of resources.

        Body: ``{"resources": [{"type": "picture", "id": 42}, …]}``

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        snapshot_id : int

        resources : typing.Sequence[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RestorePreviewResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.snapshots.preview_batch_restore(
                snapshot_id=1,
                resources=[{"key": "value"}],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.preview_batch_restore(
            snapshot_id, resources=resources, request_options=request_options
        )
        return _response.data

    async def restore_snapshot(
        self,
        snapshot_id: int,
        *,
        dry_run: typing.Optional[bool] = OMIT,
        allow_without_safety: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RestoreReportResponse:
        """
        Replace the live database with the given snapshot snapshot.

        Authentication is required.  Returns a summary of the restore.

        Body params:
            - ``dry_run``: skip the actual swap; return what the restore
              would do.
            - ``allow_without_safety``: proceed even if the pre-restore
              safety snapshot fails. The safety snapshot is the only
              rollback path; the default (False) refuses the restore with
              412 rather than silently leave the user with no recovery
              point.

        Parameters
        ----------
        snapshot_id : int

        dry_run : typing.Optional[bool]

        allow_without_safety : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RestoreReportResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.snapshots.restore_snapshot(
                snapshot_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.restore_snapshot(
            snapshot_id, dry_run=dry_run, allow_without_safety=allow_without_safety, request_options=request_options
        )
        return _response.data

    async def restore_batch(
        self,
        snapshot_id: int,
        *,
        resources: typing.Sequence[typing.Dict[str, typing.Any]],
        confirm_restore_dependencies: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RestoreReportResponse:
        """
        Restore a batch of resources from a snapshot in one operation.

        Body: ``{"resources": [{"type": "picture", "id": 42}, …],
                  "confirm_restore_dependencies": false}``

        If any item references parents (Character / PictureSet / Project)
        that have since been deleted from live, the response is HTTP 409
        with body ``{"code": "missing_dependencies", "missing": {...}}``
        and nothing is written. Retry with
        ``confirm_restore_dependencies: true`` to also restore the missing
        parents from the snapshot first.

        Authentication is required.  Returns a combined RestoreReport.

        Parameters
        ----------
        snapshot_id : int

        resources : typing.Sequence[typing.Dict[str, typing.Any]]

        confirm_restore_dependencies : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RestoreReportResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.snapshots.restore_batch(
                snapshot_id=1,
                resources=[{"key": "value"}],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.restore_batch(
            snapshot_id,
            resources=resources,
            confirm_restore_dependencies=confirm_restore_dependencies,
            request_options=request_options,
        )
        return _response.data

    async def hash_compare(
        self,
        snapshot_id: int,
        *,
        picture_ids: typing.Sequence[int],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HashCompareResponse:
        """
        Compare live metadata_hash values against a snapshot snapshot.

        For each requested picture ID, compares the ``metadata_hash`` stored
        in the live DB against the value in the snapshot.  A NULL hash on
        either side means "potentially changed" (conservative).

        Body: ``{"picture_ids": [42, 43, …]}``

        Returns:
            ``{"identical_ids": [...], "changed_ids": [...]}``

        Requires owner-level (full, unscoped) access.

        Parameters
        ----------
        snapshot_id : int

        picture_ids : typing.Sequence[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HashCompareResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.snapshots.hash_compare(
                snapshot_id=1,
                picture_ids=[1],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.hash_compare(
            snapshot_id, picture_ids=picture_ids, request_options=request_options
        )
        return _response.data

    async def restore_resource(
        self,
        snapshot_id: int,
        resource_type: str,
        resource_id: int,
        *,
        confirm_restore_dependencies: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RestoreReportResponse:
        """
        Restore a single resource from a snapshot snapshot.

        ``resource_type`` must be one of ``picture``, ``picture_set``,
        ``project``, or ``character``.

        If the snapshot rows reference parents (Character / PictureSet /
        Project) that have since been deleted from live, the response
        is HTTP 409 with body ``{"code": "missing_dependencies",
        "missing": {...}}`` and nothing is written. Retry with
        ``confirm_restore_dependencies: true`` to also restore the missing
        parents from the snapshot first.

        Authentication is required.

        Parameters
        ----------
        snapshot_id : int

        resource_type : str

        resource_id : int

        confirm_restore_dependencies : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RestoreReportResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.snapshots.restore_resource(
                snapshot_id=1,
                resource_type="picture",
                resource_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.restore_resource(
            snapshot_id,
            resource_type,
            resource_id,
            confirm_restore_dependencies=confirm_restore_dependencies,
            request_options=request_options,
        )
        return _response.data
