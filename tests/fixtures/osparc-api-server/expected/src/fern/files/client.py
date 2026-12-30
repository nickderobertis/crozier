

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.client_file_upload_data import ClientFileUploadData
from ..types.file import File
from ..types.file_upload_completion_body import FileUploadCompletionBody
from ..types.page_file import PageFile
from .raw_client import AsyncRawFilesClient, RawFilesClient
from .types.body_abort_multipart_upload_v0files_file_id_abort_post_client_file import (
    BodyAbortMultipartUploadV0FilesFileIdAbortPostClientFile,
)
from .types.body_complete_multipart_upload_v0files_file_id_complete_post_client_file import (
    BodyCompleteMultipartUploadV0FilesFileIdCompletePostClientFile,
)
from .types.get_upload_links_v0files_content_post_request import GetUploadLinksV0FilesContentPostRequest


OMIT = typing.cast(typing.Any, ...)


class FilesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFilesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFilesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFilesClient
        """
        return self._raw_client

    def list_files(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[File]:
        """
        🚨 **Deprecated**: This endpoint is deprecated and will be removed in a future release.
        Please use `GET /v0/files/page` instead.



        Lists all files stored in the system

        Added in *version 0.5*:

        Removed in *version 0.7*: This endpoint is deprecated and will be removed in a future version

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[File]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.files.list_files()
        """
        _response = self._raw_client.list_files(request_options=request_options)
        return _response.data

    def get_upload_links(
        self,
        *,
        request: GetUploadLinksV0FilesContentPostRequest,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ClientFileUploadData:
        """
        Get upload links for uploading a file to storage

        Parameters
        ----------
        request : GetUploadLinksV0FilesContentPostRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClientFileUploadData
            Successful Response

        Examples
        --------
        from fern import FernApi, UserFileToProgramJob

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.files.get_upload_links(
            request=UserFileToProgramJob(
                filename="filename",
                filesize=1,
                sha256checksum="sha256_checksum",
                program_key="program_key",
                program_version="program_version",
                job_id="job_id",
                workspace_path="workspace_path",
            ),
        )
        """
        _response = self._raw_client.get_upload_links(request=request, request_options=request_options)
        return _response.data

    def upload_file(self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None) -> File:
        """
        Uploads a single file to the system

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        File
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.files.upload_file()
        """
        _response = self._raw_client.upload_file(file=file, request_options=request_options)
        return _response.data

    def get_file(self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> File:
        """
        Gets metadata for a given file resource

        Parameters
        ----------
        file_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        File
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.files.get_file(
            file_id="file_id",
        )
        """
        _response = self._raw_client.get_file(file_id, request_options=request_options)
        return _response.data

    def delete_file(self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        file_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.files.delete_file(
            file_id="file_id",
        )
        """
        _response = self._raw_client.delete_file(file_id, request_options=request_options)
        return _response.data

    def search_files_page(
        self,
        *,
        sha256checksum: typing.Optional[str] = None,
        file_id: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageFile:
        """
        Search files

        Parameters
        ----------
        sha256checksum : typing.Optional[str]

        file_id : typing.Optional[str]

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageFile
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.files.search_files_page()
        """
        _response = self._raw_client.search_files_page(
            sha256checksum=sha256checksum, file_id=file_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    def abort_multipart_upload(
        self,
        file_id: str,
        *,
        client_file: BodyAbortMultipartUploadV0FilesFileIdAbortPostClientFile,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        file_id : str

        client_file : BodyAbortMultipartUploadV0FilesFileIdAbortPostClientFile

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi, UserFileToProgramJob

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.files.abort_multipart_upload(
            file_id="file_id",
            client_file=UserFileToProgramJob(
                filename="filename",
                filesize=1,
                sha256checksum="sha256_checksum",
                program_key="program_key",
                program_version="program_version",
                job_id="job_id",
                workspace_path="workspace_path",
            ),
        )
        """
        _response = self._raw_client.abort_multipart_upload(
            file_id, client_file=client_file, request_options=request_options
        )
        return _response.data

    def complete_multipart_upload(
        self,
        file_id: str,
        *,
        client_file: BodyCompleteMultipartUploadV0FilesFileIdCompletePostClientFile,
        uploaded_parts: FileUploadCompletionBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> File:
        """
        Parameters
        ----------
        file_id : str

        client_file : BodyCompleteMultipartUploadV0FilesFileIdCompletePostClientFile

        uploaded_parts : FileUploadCompletionBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        File
            Successful Response

        Examples
        --------
        from fern import (
            FernApi,
            FileUploadCompletionBody,
            UploadedPart,
            UserFileToProgramJob,
        )

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.files.complete_multipart_upload(
            file_id="file_id",
            client_file=UserFileToProgramJob(
                filename="filename",
                filesize=1,
                sha256checksum="sha256_checksum",
                program_key="program_key",
                program_version="program_version",
                job_id="job_id",
                workspace_path="workspace_path",
            ),
            uploaded_parts=FileUploadCompletionBody(
                parts=[
                    UploadedPart(
                        number=1,
                        e_tag="e_tag",
                    )
                ],
            ),
        )
        """
        _response = self._raw_client.complete_multipart_upload(
            file_id, client_file=client_file, uploaded_parts=uploaded_parts, request_options=request_options
        )
        return _response.data

    def download_file(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        file_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Returns a arbitrary binary data

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.files.download_file(
            file_id="file_id",
        )
        """
        with self._raw_client.download_file(file_id, request_options=request_options) as r:
            yield from r.data


class AsyncFilesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFilesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFilesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFilesClient
        """
        return self._raw_client

    async def list_files(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[File]:
        """
        🚨 **Deprecated**: This endpoint is deprecated and will be removed in a future release.
        Please use `GET /v0/files/page` instead.



        Lists all files stored in the system

        Added in *version 0.5*:

        Removed in *version 0.7*: This endpoint is deprecated and will be removed in a future version

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[File]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.files.list_files()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_files(request_options=request_options)
        return _response.data

    async def get_upload_links(
        self,
        *,
        request: GetUploadLinksV0FilesContentPostRequest,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ClientFileUploadData:
        """
        Get upload links for uploading a file to storage

        Parameters
        ----------
        request : GetUploadLinksV0FilesContentPostRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClientFileUploadData
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, UserFileToProgramJob

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.files.get_upload_links(
                request=UserFileToProgramJob(
                    filename="filename",
                    filesize=1,
                    sha256checksum="sha256_checksum",
                    program_key="program_key",
                    program_version="program_version",
                    job_id="job_id",
                    workspace_path="workspace_path",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_upload_links(request=request, request_options=request_options)
        return _response.data

    async def upload_file(self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None) -> File:
        """
        Uploads a single file to the system

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        File
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.files.upload_file()


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_file(file=file, request_options=request_options)
        return _response.data

    async def get_file(self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> File:
        """
        Gets metadata for a given file resource

        Parameters
        ----------
        file_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        File
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.files.get_file(
                file_id="file_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_file(file_id, request_options=request_options)
        return _response.data

    async def delete_file(self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Any:
        """
        Parameters
        ----------
        file_id : str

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

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.files.delete_file(
                file_id="file_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_file(file_id, request_options=request_options)
        return _response.data

    async def search_files_page(
        self,
        *,
        sha256checksum: typing.Optional[str] = None,
        file_id: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageFile:
        """
        Search files

        Parameters
        ----------
        sha256checksum : typing.Optional[str]

        file_id : typing.Optional[str]

        limit : typing.Optional[int]

        offset : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageFile
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.files.search_files_page()


        asyncio.run(main())
        """
        _response = await self._raw_client.search_files_page(
            sha256checksum=sha256checksum, file_id=file_id, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data

    async def abort_multipart_upload(
        self,
        file_id: str,
        *,
        client_file: BodyAbortMultipartUploadV0FilesFileIdAbortPostClientFile,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Any:
        """
        Parameters
        ----------
        file_id : str

        client_file : BodyAbortMultipartUploadV0FilesFileIdAbortPostClientFile

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, UserFileToProgramJob

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.files.abort_multipart_upload(
                file_id="file_id",
                client_file=UserFileToProgramJob(
                    filename="filename",
                    filesize=1,
                    sha256checksum="sha256_checksum",
                    program_key="program_key",
                    program_version="program_version",
                    job_id="job_id",
                    workspace_path="workspace_path",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.abort_multipart_upload(
            file_id, client_file=client_file, request_options=request_options
        )
        return _response.data

    async def complete_multipart_upload(
        self,
        file_id: str,
        *,
        client_file: BodyCompleteMultipartUploadV0FilesFileIdCompletePostClientFile,
        uploaded_parts: FileUploadCompletionBody,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> File:
        """
        Parameters
        ----------
        file_id : str

        client_file : BodyCompleteMultipartUploadV0FilesFileIdCompletePostClientFile

        uploaded_parts : FileUploadCompletionBody

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        File
            Successful Response

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            FileUploadCompletionBody,
            UploadedPart,
            UserFileToProgramJob,
        )

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.files.complete_multipart_upload(
                file_id="file_id",
                client_file=UserFileToProgramJob(
                    filename="filename",
                    filesize=1,
                    sha256checksum="sha256_checksum",
                    program_key="program_key",
                    program_version="program_version",
                    job_id="job_id",
                    workspace_path="workspace_path",
                ),
                uploaded_parts=FileUploadCompletionBody(
                    parts=[
                        UploadedPart(
                            number=1,
                            e_tag="e_tag",
                        )
                    ],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.complete_multipart_upload(
            file_id, client_file=client_file, uploaded_parts=uploaded_parts, request_options=request_options
        )
        return _response.data

    async def download_file(
        self, file_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        file_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Returns a arbitrary binary data

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.files.download_file(
                file_id="file_id",
            )


        asyncio.run(main())
        """
        async with self._raw_client.download_file(file_id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk
