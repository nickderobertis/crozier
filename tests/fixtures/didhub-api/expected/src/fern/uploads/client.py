

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.file_metadata import FileMetadata
from ..types.file_metadata_batch import FileMetadataBatch
from ..types.upload import Upload
from ..types.upload_list_response import UploadListResponse
from .raw_client import AsyncRawUploadsClient, RawUploadsClient


OMIT = typing.cast(typing.Any, ...)


class UploadsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUploadsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUploadsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUploadsClient
        """
        return self._raw_client

    def list_uploads(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UploadListResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        search : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadListResponse
            Paginated uploads

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.uploads.list_uploads()
        """
        _response = self._raw_client.list_uploads(
            page=page, per_page=per_page, search=search, request_options=request_options
        )
        return _response.data

    def create_upload(
        self,
        *,
        filename: str,
        size_bytes: int,
        storage_id: str,
        content_type: typing.Optional[str] = OMIT,
        checksum: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Upload:
        """
        Parameters
        ----------
        filename : str

        size_bytes : int

        storage_id : str

        content_type : typing.Optional[str]

        checksum : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Upload
            Created upload

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.uploads.create_upload(
            filename="filename",
            size_bytes=1,
            storage_id="storageId",
        )
        """
        _response = self._raw_client.create_upload(
            filename=filename,
            size_bytes=size_bytes,
            storage_id=storage_id,
            content_type=content_type,
            checksum=checksum,
            request_options=request_options,
        )
        return _response.data

    def delete_upload(
        self,
        upload_id: str,
        *,
        force: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        upload_id : str

        force : typing.Optional[bool]
            Force deletion from storage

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
        client.uploads.delete_upload(
            upload_id="uploadId",
        )
        """
        _response = self._raw_client.delete_upload(upload_id, force=force, request_options=request_options)
        return _response.data

    def serve_stored_file(
        self,
        file_id: str,
        *,
        w: typing.Optional[int] = None,
        h: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FileMetadata:
        """
        Parameters
        ----------
        file_id : str

        w : typing.Optional[int]
            Desired width in pixels for an image thumbnail. If provided, server will return a resized thumbnail (maintains aspect ratio).

        h : typing.Optional[int]
            Desired height in pixels for an image thumbnail. If provided with w, server will fit image into w x h preserving aspect ratio.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FileMetadata
            File metadata (URL to fetch raw content)

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.uploads.serve_stored_file(
            file_id="fileId",
        )
        """
        _response = self._raw_client.serve_stored_file(file_id, w=w, h=h, request_options=request_options)
        return _response.data

    def serve_stored_files_batch(
        self,
        *,
        ids: str,
        w: typing.Optional[int] = None,
        h: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FileMetadataBatch:
        """
        Parameters
        ----------
        ids : str
            Comma-separated list of file ids to retrieve

        w : typing.Optional[int]
            Desired width in pixels for thumbnails returned in the batch. Optional.

        h : typing.Optional[int]
            Desired height in pixels for thumbnails returned in the batch. Optional.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FileMetadataBatch
            Array of file metadata objects (each contains a URL to fetch raw content)

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.uploads.serve_stored_files_batch(
            ids="ids",
        )
        """
        _response = self._raw_client.serve_stored_files_batch(ids=ids, w=w, h=h, request_options=request_options)
        return _response.data

    def serve_stored_file_content(
        self,
        file_id: str,
        *,
        w: typing.Optional[int] = None,
        h: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        file_id : str

        w : typing.Optional[int]
            Desired width in pixels for an image thumbnail. If provided, server will return a resized thumbnail (maintains aspect ratio).

        h : typing.Optional[int]
            Desired height in pixels for an image thumbnail. If provided with w, server will fit image into w x h preserving aspect ratio.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Raw file bytes

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.uploads.serve_stored_file_content(
            file_id="fileId",
        )
        """
        with self._raw_client.serve_stored_file_content(file_id, w=w, h=h, request_options=request_options) as r:
            yield from r.data


class AsyncUploadsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUploadsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUploadsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUploadsClient
        """
        return self._raw_client

    async def list_uploads(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UploadListResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        search : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UploadListResponse
            Paginated uploads

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.uploads.list_uploads()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_uploads(
            page=page, per_page=per_page, search=search, request_options=request_options
        )
        return _response.data

    async def create_upload(
        self,
        *,
        filename: str,
        size_bytes: int,
        storage_id: str,
        content_type: typing.Optional[str] = OMIT,
        checksum: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Upload:
        """
        Parameters
        ----------
        filename : str

        size_bytes : int

        storage_id : str

        content_type : typing.Optional[str]

        checksum : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Upload
            Created upload

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.uploads.create_upload(
                filename="filename",
                size_bytes=1,
                storage_id="storageId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_upload(
            filename=filename,
            size_bytes=size_bytes,
            storage_id=storage_id,
            content_type=content_type,
            checksum=checksum,
            request_options=request_options,
        )
        return _response.data

    async def delete_upload(
        self,
        upload_id: str,
        *,
        force: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        upload_id : str

        force : typing.Optional[bool]
            Force deletion from storage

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
            await client.uploads.delete_upload(
                upload_id="uploadId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_upload(upload_id, force=force, request_options=request_options)
        return _response.data

    async def serve_stored_file(
        self,
        file_id: str,
        *,
        w: typing.Optional[int] = None,
        h: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FileMetadata:
        """
        Parameters
        ----------
        file_id : str

        w : typing.Optional[int]
            Desired width in pixels for an image thumbnail. If provided, server will return a resized thumbnail (maintains aspect ratio).

        h : typing.Optional[int]
            Desired height in pixels for an image thumbnail. If provided with w, server will fit image into w x h preserving aspect ratio.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FileMetadata
            File metadata (URL to fetch raw content)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.uploads.serve_stored_file(
                file_id="fileId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.serve_stored_file(file_id, w=w, h=h, request_options=request_options)
        return _response.data

    async def serve_stored_files_batch(
        self,
        *,
        ids: str,
        w: typing.Optional[int] = None,
        h: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FileMetadataBatch:
        """
        Parameters
        ----------
        ids : str
            Comma-separated list of file ids to retrieve

        w : typing.Optional[int]
            Desired width in pixels for thumbnails returned in the batch. Optional.

        h : typing.Optional[int]
            Desired height in pixels for thumbnails returned in the batch. Optional.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FileMetadataBatch
            Array of file metadata objects (each contains a URL to fetch raw content)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.uploads.serve_stored_files_batch(
                ids="ids",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.serve_stored_files_batch(ids=ids, w=w, h=h, request_options=request_options)
        return _response.data

    async def serve_stored_file_content(
        self,
        file_id: str,
        *,
        w: typing.Optional[int] = None,
        h: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        file_id : str

        w : typing.Optional[int]
            Desired width in pixels for an image thumbnail. If provided, server will return a resized thumbnail (maintains aspect ratio).

        h : typing.Optional[int]
            Desired height in pixels for an image thumbnail. If provided with w, server will fit image into w x h preserving aspect ratio.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Raw file bytes

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.uploads.serve_stored_file_content(
                file_id="fileId",
            )


        asyncio.run(main())
        """
        async with self._raw_client.serve_stored_file_content(file_id, w=w, h=h, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk
