

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.app import App
from ..types.backup_bundle import BackupBundle
from .raw_client import AsyncRawBackupClient, RawBackupClient
from .types.backup_snapshots_config_cadence import BackupSnapshotsConfigCadence
from .types.get_api_backup_snapshots_response import GetApiBackupSnapshotsResponse
from .types.post_api_backup_preview_response import PostApiBackupPreviewResponse
from .types.post_api_backup_restore_request_allow_untrusted import PostApiBackupRestoreRequestAllowUntrusted


OMIT = typing.cast(typing.Any, ...)


class BackupClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBackupClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBackupClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBackupClient
        """
        return self._raw_client

    def export_a_versioned_backup_bundle(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BackupBundle:
        """
        Returns a JSON bundle with every app, label, snapshot, annotation,
        notification, focus state, and feature-flag override. Signed with this
        install's key, so it restores here without extra flags.

        This read requires the admin token whenever `AUDITOR_ADMIN_TOKEN` is
        set OR the instance is network-exposed. `/api/backup/` is one of the
        proxy's gated read prefixes, and this handler additionally checks
        `adminTokenConfigured() || isNetworkExposed()` — so a loopback-only
        install with a token configured still gets a 401.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BackupBundle
            JSON bundle.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.backup.export_a_versioned_backup_bundle()
        """
        _response = self._raw_client.export_a_versioned_backup_bundle(request_options=request_options)
        return _response.data

    def preview_a_bundle_before_restore(
        self,
        *,
        version: typing.Optional[int] = OMIT,
        exported_at: typing.Optional[int] = OMIT,
        apps: typing.Optional[typing.Sequence[App]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiBackupPreviewResponse:
        """
        Read-only — returns a summary of what would be replaced if this bundle
        were restored. Use before calling `POST /api/backup/restore`.

        Parameters
        ----------
        version : typing.Optional[int]
            Bundle format version — not the app version.

        exported_at : typing.Optional[int]

        apps : typing.Optional[typing.Sequence[App]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiBackupPreviewResponse
            Preview of the restore impact.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.backup.preview_a_bundle_before_restore()
        """
        _response = self._raw_client.preview_a_bundle_before_restore(
            version=version, exported_at=exported_at, apps=apps, request_options=request_options
        )
        return _response.data

    def restore_a_backup_bundle(
        self,
        *,
        allow_untrusted: typing.Optional[PostApiBackupRestoreRequestAllowUntrusted] = None,
        version: typing.Optional[int] = OMIT,
        exported_at: typing.Optional[int] = OMIT,
        apps: typing.Optional[typing.Sequence[App]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Wipes the existing database and reloads from the bundle. There is no
        `confirm` parameter — the typed `RESTORE` step exists only in the
        browser UI, so an API call restores immediately.

        Envelopes are HMAC-signed with a key unique to the exporting install.
        A bundle from anywhere else fails verification and is rejected with
        409 unless `allowUntrusted` is set.

        Rate-limited to 3 attempts per 10 minutes.

        Parameters
        ----------
        allow_untrusted : typing.Optional[PostApiBackupRestoreRequestAllowUntrusted]
            Restore a bundle whose signature doesn't match this install.
            Equivalent to the `x-allow-untrusted-backup` header.

        version : typing.Optional[int]
            Bundle format version — not the app version.

        exported_at : typing.Optional[int]

        apps : typing.Optional[typing.Sequence[App]]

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
        client.backup.restore_a_backup_bundle()
        """
        _response = self._raw_client.restore_a_backup_bundle(
            allow_untrusted=allow_untrusted,
            version=version,
            exported_at=exported_at,
            apps=apps,
            request_options=request_options,
        )
        return _response.data

    def list_server_local_rolling_snapshots(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiBackupSnapshotsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiBackupSnapshotsResponse
            Snapshot files in `data/backups/` under the data directory.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.backup.list_server_local_rolling_snapshots()
        """
        _response = self._raw_client.list_server_local_rolling_snapshots(request_options=request_options)
        return _response.data

    def create_a_server_local_snapshot_now(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.backup.create_a_server_local_snapshot_now()
        """
        _response = self._raw_client.create_a_server_local_snapshot_now(request_options=request_options)
        return _response.data

    def update_snapshot_schedule_retention(
        self,
        *,
        cadence: typing.Optional[BackupSnapshotsConfigCadence] = OMIT,
        retention: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        cadence : typing.Optional[BackupSnapshotsConfigCadence]

        retention : typing.Optional[int]
            How many recent snapshots to keep.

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
        client.backup.update_snapshot_schedule_retention()
        """
        _response = self._raw_client.update_snapshot_schedule_retention(
            cadence=cadence, retention=retention, request_options=request_options
        )
        return _response.data

    def download_one_server_local_snapshot_file(
        self, filename: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BackupBundle:
        """
        Parameters
        ----------
        filename : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BackupBundle
            JSON bundle.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.backup.download_one_server_local_snapshot_file(
            filename="filename",
        )
        """
        _response = self._raw_client.download_one_server_local_snapshot_file(filename, request_options=request_options)
        return _response.data


class AsyncBackupClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBackupClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBackupClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBackupClient
        """
        return self._raw_client

    async def export_a_versioned_backup_bundle(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BackupBundle:
        """
        Returns a JSON bundle with every app, label, snapshot, annotation,
        notification, focus state, and feature-flag override. Signed with this
        install's key, so it restores here without extra flags.

        This read requires the admin token whenever `AUDITOR_ADMIN_TOKEN` is
        set OR the instance is network-exposed. `/api/backup/` is one of the
        proxy's gated read prefixes, and this handler additionally checks
        `adminTokenConfigured() || isNetworkExposed()` — so a loopback-only
        install with a token configured still gets a 401.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BackupBundle
            JSON bundle.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.backup.export_a_versioned_backup_bundle()


        asyncio.run(main())
        """
        _response = await self._raw_client.export_a_versioned_backup_bundle(request_options=request_options)
        return _response.data

    async def preview_a_bundle_before_restore(
        self,
        *,
        version: typing.Optional[int] = OMIT,
        exported_at: typing.Optional[int] = OMIT,
        apps: typing.Optional[typing.Sequence[App]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostApiBackupPreviewResponse:
        """
        Read-only — returns a summary of what would be replaced if this bundle
        were restored. Use before calling `POST /api/backup/restore`.

        Parameters
        ----------
        version : typing.Optional[int]
            Bundle format version — not the app version.

        exported_at : typing.Optional[int]

        apps : typing.Optional[typing.Sequence[App]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiBackupPreviewResponse
            Preview of the restore impact.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.backup.preview_a_bundle_before_restore()


        asyncio.run(main())
        """
        _response = await self._raw_client.preview_a_bundle_before_restore(
            version=version, exported_at=exported_at, apps=apps, request_options=request_options
        )
        return _response.data

    async def restore_a_backup_bundle(
        self,
        *,
        allow_untrusted: typing.Optional[PostApiBackupRestoreRequestAllowUntrusted] = None,
        version: typing.Optional[int] = OMIT,
        exported_at: typing.Optional[int] = OMIT,
        apps: typing.Optional[typing.Sequence[App]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Wipes the existing database and reloads from the bundle. There is no
        `confirm` parameter — the typed `RESTORE` step exists only in the
        browser UI, so an API call restores immediately.

        Envelopes are HMAC-signed with a key unique to the exporting install.
        A bundle from anywhere else fails verification and is rejected with
        409 unless `allowUntrusted` is set.

        Rate-limited to 3 attempts per 10 minutes.

        Parameters
        ----------
        allow_untrusted : typing.Optional[PostApiBackupRestoreRequestAllowUntrusted]
            Restore a bundle whose signature doesn't match this install.
            Equivalent to the `x-allow-untrusted-backup` header.

        version : typing.Optional[int]
            Bundle format version — not the app version.

        exported_at : typing.Optional[int]

        apps : typing.Optional[typing.Sequence[App]]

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
            await client.backup.restore_a_backup_bundle()


        asyncio.run(main())
        """
        _response = await self._raw_client.restore_a_backup_bundle(
            allow_untrusted=allow_untrusted,
            version=version,
            exported_at=exported_at,
            apps=apps,
            request_options=request_options,
        )
        return _response.data

    async def list_server_local_rolling_snapshots(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiBackupSnapshotsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiBackupSnapshotsResponse
            Snapshot files in `data/backups/` under the data directory.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.backup.list_server_local_rolling_snapshots()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_server_local_rolling_snapshots(request_options=request_options)
        return _response.data

    async def create_a_server_local_snapshot_now(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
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
            await client.backup.create_a_server_local_snapshot_now()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_server_local_snapshot_now(request_options=request_options)
        return _response.data

    async def update_snapshot_schedule_retention(
        self,
        *,
        cadence: typing.Optional[BackupSnapshotsConfigCadence] = OMIT,
        retention: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        cadence : typing.Optional[BackupSnapshotsConfigCadence]

        retention : typing.Optional[int]
            How many recent snapshots to keep.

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
            await client.backup.update_snapshot_schedule_retention()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_snapshot_schedule_retention(
            cadence=cadence, retention=retention, request_options=request_options
        )
        return _response.data

    async def download_one_server_local_snapshot_file(
        self, filename: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BackupBundle:
        """
        Parameters
        ----------
        filename : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BackupBundle
            JSON bundle.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.backup.download_one_server_local_snapshot_file(
                filename="filename",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_one_server_local_snapshot_file(
            filename, request_options=request_options
        )
        return _response.data
