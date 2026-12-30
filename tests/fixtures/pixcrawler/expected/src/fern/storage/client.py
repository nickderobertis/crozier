

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.backend_schemas_storage_storage_tier import BackendSchemasStorageStorageTier
from ..types.cleanup_response import CleanupResponse
from ..types.file_list_response import FileListResponse
from ..types.storage_usage_response import StorageUsageResponse
from .raw_client import AsyncRawStorageClient, RawStorageClient
from .types.generate_presigned_url_response_value import GeneratePresignedUrlResponseValue


OMIT = typing.cast(typing.Any, ...)


class StorageClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStorageClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStorageClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStorageClient
        """
        return self._raw_client

    def get_storage_usage(self, *, request_options: typing.Optional[RequestOptions] = None) -> StorageUsageResponse:
        """
        Retrieve detailed storage usage statistics and metrics.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StorageUsageResponse
            Successfully retrieved storage usage

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.storage.get_storage_usage()
        """
        _response = self._raw_client.get_storage_usage(request_options=request_options)
        return _response.data

    def list_storage_files(
        self, *, prefix: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> FileListResponse:
        """
        List all files in storage with optional path prefix filtering.

        Parameters
        ----------
        prefix : typing.Optional[str]
            Filter files by prefix (e.g., 'images/dataset-1/')

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FileListResponse
            Successfully retrieved file list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.storage.list_storage_files()
        """
        _response = self._raw_client.list_storage_files(prefix=prefix, request_options=request_options)
        return _response.data

    def cleanup_old_files(
        self,
        *,
        days_old: int,
        storage_tier: typing.Optional[BackendSchemasStorageStorageTier] = OMIT,
        dry_run: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CleanupResponse:
        """
        Remove old files from storage based on age threshold.

        Parameters
        ----------
        days_old : int
            Delete files older than this many days

        storage_tier : typing.Optional[BackendSchemasStorageStorageTier]
            Specific storage tier to clean (optional)

        dry_run : typing.Optional[bool]
            If true, only simulate cleanup without deleting

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CleanupResponse
            Cleanup completed successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.storage.cleanup_old_files(
            days_old=30,
        )
        """
        _response = self._raw_client.cleanup_old_files(
            days_old=days_old, storage_tier=storage_tier, dry_run=dry_run, request_options=request_options
        )
        return _response.data

    def generate_presigned_url(
        self,
        *,
        path: str,
        expires_in: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, GeneratePresignedUrlResponseValue]:
        """
        Create a temporary presigned URL for secure file access.

        Parameters
        ----------
        path : str
            Path to the file in storage (e.g., 'images/dataset-1/img001.jpg')

        expires_in : typing.Optional[int]
            URL expiration time in seconds (60-86400)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, GeneratePresignedUrlResponseValue]
            Presigned URL generated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.storage.generate_presigned_url(
            path="path",
        )
        """
        _response = self._raw_client.generate_presigned_url(
            path=path, expires_in=expires_in, request_options=request_options
        )
        return _response.data


class AsyncStorageClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStorageClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStorageClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStorageClient
        """
        return self._raw_client

    async def get_storage_usage(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StorageUsageResponse:
        """
        Retrieve detailed storage usage statistics and metrics.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StorageUsageResponse
            Successfully retrieved storage usage

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.storage.get_storage_usage()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_storage_usage(request_options=request_options)
        return _response.data

    async def list_storage_files(
        self, *, prefix: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> FileListResponse:
        """
        List all files in storage with optional path prefix filtering.

        Parameters
        ----------
        prefix : typing.Optional[str]
            Filter files by prefix (e.g., 'images/dataset-1/')

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FileListResponse
            Successfully retrieved file list

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.storage.list_storage_files()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_storage_files(prefix=prefix, request_options=request_options)
        return _response.data

    async def cleanup_old_files(
        self,
        *,
        days_old: int,
        storage_tier: typing.Optional[BackendSchemasStorageStorageTier] = OMIT,
        dry_run: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CleanupResponse:
        """
        Remove old files from storage based on age threshold.

        Parameters
        ----------
        days_old : int
            Delete files older than this many days

        storage_tier : typing.Optional[BackendSchemasStorageStorageTier]
            Specific storage tier to clean (optional)

        dry_run : typing.Optional[bool]
            If true, only simulate cleanup without deleting

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CleanupResponse
            Cleanup completed successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.storage.cleanup_old_files(
                days_old=30,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cleanup_old_files(
            days_old=days_old, storage_tier=storage_tier, dry_run=dry_run, request_options=request_options
        )
        return _response.data

    async def generate_presigned_url(
        self,
        *,
        path: str,
        expires_in: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Dict[str, GeneratePresignedUrlResponseValue]:
        """
        Create a temporary presigned URL for secure file access.

        Parameters
        ----------
        path : str
            Path to the file in storage (e.g., 'images/dataset-1/img001.jpg')

        expires_in : typing.Optional[int]
            URL expiration time in seconds (60-86400)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, GeneratePresignedUrlResponseValue]
            Presigned URL generated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.storage.generate_presigned_url(
                path="path",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_presigned_url(
            path=path, expires_in=expires_in, request_options=request_options
        )
        return _response.data
