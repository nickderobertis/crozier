

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.database_backup_list_response_dto import DatabaseBackupListResponseDto
from .raw_client import AsyncRawDatabaseBackupsAdminClient, RawDatabaseBackupsAdminClient


OMIT = typing.cast(typing.Any, ...)


class DatabaseBackupsAdminClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDatabaseBackupsAdminClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDatabaseBackupsAdminClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDatabaseBackupsAdminClient
        """
        return self._raw_client

    def list_database_backups(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DatabaseBackupListResponseDto:
        """
        Get the list of the successful and failed backups

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatabaseBackupListResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.database_backups_admin.list_database_backups()
        """
        _response = self._raw_client.list_database_backups(request_options=request_options)
        return _response.data

    def delete_database_backup(
        self, *, backups: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a backup by its filename

        Parameters
        ----------
        backups : typing.Sequence[str]
            Backup filenames to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.database_backups_admin.delete_database_backup(
            backups=["backups"],
        )
        """
        _response = self._raw_client.delete_database_backup(backups=backups, request_options=request_options)
        return _response.data

    def start_database_restore_flow(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Put Immich into maintenance mode to restore a backup (Immich must not be configured)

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.database_backups_admin.start_database_restore_flow()
        """
        _response = self._raw_client.start_database_restore_flow(request_options=request_options)
        return _response.data

    def upload_database_backup(
        self, *, file: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Uploads .sql/.sql.gz file to restore backup from

        Parameters
        ----------
        file : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.database_backups_admin.upload_database_backup()
        """
        _response = self._raw_client.upload_database_backup(file=file, request_options=request_options)
        return _response.data

    def download_database_backup(
        self, filename: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Downloads the database backup file

        Parameters
        ----------
        filename : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]

        """
        with self._raw_client.download_database_backup(filename, request_options=request_options) as r:
            yield from r.data


class AsyncDatabaseBackupsAdminClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDatabaseBackupsAdminClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDatabaseBackupsAdminClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDatabaseBackupsAdminClient
        """
        return self._raw_client

    async def list_database_backups(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DatabaseBackupListResponseDto:
        """
        Get the list of the successful and failed backups

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DatabaseBackupListResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.database_backups_admin.list_database_backups()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_database_backups(request_options=request_options)
        return _response.data

    async def delete_database_backup(
        self, *, backups: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a backup by its filename

        Parameters
        ----------
        backups : typing.Sequence[str]
            Backup filenames to delete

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.database_backups_admin.delete_database_backup(
                backups=["backups"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_database_backup(backups=backups, request_options=request_options)
        return _response.data

    async def start_database_restore_flow(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Put Immich into maintenance mode to restore a backup (Immich must not be configured)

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.database_backups_admin.start_database_restore_flow()


        asyncio.run(main())
        """
        _response = await self._raw_client.start_database_restore_flow(request_options=request_options)
        return _response.data

    async def upload_database_backup(
        self, *, file: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Uploads .sql/.sql.gz file to restore backup from

        Parameters
        ----------
        file : typing.Optional[core.File]
            See core.File for more documentation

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.database_backups_admin.upload_database_backup()


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_database_backup(file=file, request_options=request_options)
        return _response.data

    async def download_database_backup(
        self, filename: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Downloads the database backup file

        Parameters
        ----------
        filename : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]

        """
        async with self._raw_client.download_database_backup(filename, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk
