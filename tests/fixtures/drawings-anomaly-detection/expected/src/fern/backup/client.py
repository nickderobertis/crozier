

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawBackupClient, RawBackupClient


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

    def create_database_backup(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Create a database-only backup.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.backup.create_database_backup()
        """
        _response = self._raw_client.create_database_backup(request_options=request_options)
        return _response.data

    def download_backup(
        self, backup_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Download a specific backup file.

        Parameters
        ----------
        backup_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.backup.download_backup(
            backup_name="backup_name",
        )
        """
        _response = self._raw_client.download_backup(backup_name, request_options=request_options)
        return _response.data

    def create_full_backup(
        self, *, include_files: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Create a full system backup including database and files.

        Parameters
        ----------
        include_files : typing.Optional[bool]
            Include uploaded files and generated content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.backup.create_full_backup()
        """
        _response = self._raw_client.create_full_backup(include_files=include_files, request_options=request_options)
        return _response.data

    def list_backups(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Get list of available backup files.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.backup.list_backups()
        """
        _response = self._raw_client.list_backups(request_options=request_options)
        return _response.data

    def restore_from_backup(
        self, *, backup_name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Restore system from a backup file.

        Parameters
        ----------
        backup_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.backup.restore_from_backup(
            backup_name="backup_name",
        )
        """
        _response = self._raw_client.restore_from_backup(backup_name=backup_name, request_options=request_options)
        return _response.data

    def upload_backup(self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Upload a backup file for restoration.

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.backup.upload_backup()
        """
        _response = self._raw_client.upload_backup(file=file, request_options=request_options)
        return _response.data

    def delete_backup(self, backup_name: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Delete a specific backup file.

        Parameters
        ----------
        backup_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.backup.delete_backup(
            backup_name="backup_name",
        )
        """
        _response = self._raw_client.delete_backup(backup_name, request_options=request_options)
        return _response.data

    def cleanup_backups(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Clean up old backup files based on retention policy.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.backup.cleanup_backups()
        """
        _response = self._raw_client.cleanup_backups(request_options=request_options)
        return _response.data

    def export_data(
        self,
        *,
        format: typing.Optional[str] = None,
        include_embeddings: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Export system data in specified format.

        Parameters
        ----------
        format : typing.Optional[str]
            Export format

        include_embeddings : typing.Optional[bool]
            Include embedding vectors

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.backup.export_data()
        """
        _response = self._raw_client.export_data(
            format=format, include_embeddings=include_embeddings, request_options=request_options
        )
        return _response.data

    def download_export(
        self, export_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Download an exported data file.

        Parameters
        ----------
        export_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.backup.download_export(
            export_name="export_name",
        )
        """
        _response = self._raw_client.download_export(export_name, request_options=request_options)
        return _response.data

    def cleanup_storage(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Clean up temporary files and orphaned data.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.backup.cleanup_storage()
        """
        _response = self._raw_client.cleanup_storage(request_options=request_options)
        return _response.data

    def get_storage_info(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Get information about storage usage and organization.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.backup.get_storage_info()
        """
        _response = self._raw_client.get_storage_info(request_options=request_options)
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

    async def create_database_backup(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Create a database-only backup.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.backup.create_database_backup()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_database_backup(request_options=request_options)
        return _response.data

    async def download_backup(
        self, backup_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Download a specific backup file.

        Parameters
        ----------
        backup_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.backup.download_backup(
                backup_name="backup_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_backup(backup_name, request_options=request_options)
        return _response.data

    async def create_full_backup(
        self, *, include_files: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Create a full system backup including database and files.

        Parameters
        ----------
        include_files : typing.Optional[bool]
            Include uploaded files and generated content

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.backup.create_full_backup()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_full_backup(
            include_files=include_files, request_options=request_options
        )
        return _response.data

    async def list_backups(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Get list of available backup files.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.backup.list_backups()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_backups(request_options=request_options)
        return _response.data

    async def restore_from_backup(
        self, *, backup_name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Restore system from a backup file.

        Parameters
        ----------
        backup_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.backup.restore_from_backup(
                backup_name="backup_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.restore_from_backup(backup_name=backup_name, request_options=request_options)
        return _response.data

    async def upload_backup(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Upload a backup file for restoration.

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.backup.upload_backup()


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_backup(file=file, request_options=request_options)
        return _response.data

    async def delete_backup(
        self, backup_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Delete a specific backup file.

        Parameters
        ----------
        backup_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.backup.delete_backup(
                backup_name="backup_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_backup(backup_name, request_options=request_options)
        return _response.data

    async def cleanup_backups(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Clean up old backup files based on retention policy.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.backup.cleanup_backups()


        asyncio.run(main())
        """
        _response = await self._raw_client.cleanup_backups(request_options=request_options)
        return _response.data

    async def export_data(
        self,
        *,
        format: typing.Optional[str] = None,
        include_embeddings: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Export system data in specified format.

        Parameters
        ----------
        format : typing.Optional[str]
            Export format

        include_embeddings : typing.Optional[bool]
            Include embedding vectors

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.backup.export_data()


        asyncio.run(main())
        """
        _response = await self._raw_client.export_data(
            format=format, include_embeddings=include_embeddings, request_options=request_options
        )
        return _response.data

    async def download_export(
        self, export_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Download an exported data file.

        Parameters
        ----------
        export_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.backup.download_export(
                export_name="export_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.download_export(export_name, request_options=request_options)
        return _response.data

    async def cleanup_storage(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Clean up temporary files and orphaned data.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.backup.cleanup_storage()


        asyncio.run(main())
        """
        _response = await self._raw_client.cleanup_storage(request_options=request_options)
        return _response.data

    async def get_storage_info(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Get information about storage usage and organization.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.backup.get_storage_info()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_storage_info(request_options=request_options)
        return _response.data
