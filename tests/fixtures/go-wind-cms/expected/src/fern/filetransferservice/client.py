

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.storage_service_v1download_file_response import StorageServiceV1DownloadFileResponse
from ..types.storage_service_v1presign_option import StorageServiceV1PresignOption
from ..types.storage_service_v1storage_object import StorageServiceV1StorageObject
from ..types.storage_service_v1upload_file_response import StorageServiceV1UploadFileResponse
from .raw_client import AsyncRawFiletransferserviceClient, RawFiletransferserviceClient


OMIT = typing.cast(typing.Any, ...)


class FiletransferserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFiletransferserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFiletransferserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFiletransferserviceClient
        """
        return self._raw_client

    def downloadfile(
        self,
        *,
        file_id: typing.Optional[int] = None,
        storage_object_bucket_name: typing.Optional[str] = None,
        storage_object_file_directory: typing.Optional[str] = None,
        storage_object_object_name: typing.Optional[str] = None,
        download_url: typing.Optional[str] = None,
        range_start: typing.Optional[str] = None,
        range_end: typing.Optional[str] = None,
        prefer_presigned_url: typing.Optional[bool] = None,
        presign_expire_seconds: typing.Optional[int] = None,
        disposition: typing.Optional[str] = None,
        accept_mime: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StorageServiceV1DownloadFileResponse:
        """
        下载文件

        Parameters
        ----------
        file_id : typing.Optional[int]

        storage_object_bucket_name : typing.Optional[str]

        storage_object_file_directory : typing.Optional[str]

        storage_object_object_name : typing.Optional[str]

        download_url : typing.Optional[str]

        range_start : typing.Optional[str]
            可选的分段下载范围（闭区间 start，开区间 end；为 0/0 表示全量）

        range_end : typing.Optional[str]

        prefer_presigned_url : typing.Optional[bool]

        presign_expire_seconds : typing.Optional[int]

        disposition : typing.Optional[str]

        accept_mime : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StorageServiceV1DownloadFileResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.filetransferservice.downloadfile()
        """
        _response = self._raw_client.downloadfile(
            file_id=file_id,
            storage_object_bucket_name=storage_object_bucket_name,
            storage_object_file_directory=storage_object_file_directory,
            storage_object_object_name=storage_object_object_name,
            download_url=download_url,
            range_start=range_start,
            range_end=range_end,
            prefer_presigned_url=prefer_presigned_url,
            presign_expire_seconds=presign_expire_seconds,
            disposition=disposition,
            accept_mime=accept_mime,
            request_options=request_options,
        )
        return _response.data

    def postuploadfile(
        self,
        *,
        storage_object: typing.Optional[StorageServiceV1StorageObject] = OMIT,
        file: typing.Optional[str] = OMIT,
        presign: typing.Optional[StorageServiceV1PresignOption] = OMIT,
        source_file_name: typing.Optional[str] = OMIT,
        mime: typing.Optional[str] = OMIT,
        size: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[int] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StorageServiceV1UploadFileResponse:
        """
        上传文件 POST 方式

        Parameters
        ----------
        storage_object : typing.Optional[StorageServiceV1StorageObject]

        file : typing.Optional[str]
            直接上传的文件内容（内联字节）

        presign : typing.Optional[StorageServiceV1PresignOption]

        source_file_name : typing.Optional[str]
            原文件文件名

        mime : typing.Optional[str]
            文件的MIME类型

        size : typing.Optional[str]
            文件大小（字节）

        tenant_id : typing.Optional[int]
            租户ID，0代表系统全局角色

        user_id : typing.Optional[int]
            用户ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StorageServiceV1UploadFileResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.filetransferservice.postuploadfile()
        """
        _response = self._raw_client.postuploadfile(
            storage_object=storage_object,
            file=file,
            presign=presign,
            source_file_name=source_file_name,
            mime=mime,
            size=size,
            tenant_id=tenant_id,
            user_id=user_id,
            request_options=request_options,
        )
        return _response.data

    def putuploadfile(
        self,
        *,
        storage_object: typing.Optional[StorageServiceV1StorageObject] = OMIT,
        file: typing.Optional[str] = OMIT,
        presign: typing.Optional[StorageServiceV1PresignOption] = OMIT,
        source_file_name: typing.Optional[str] = OMIT,
        mime: typing.Optional[str] = OMIT,
        size: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[int] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StorageServiceV1UploadFileResponse:
        """
        上传文件 PUT 方式

        Parameters
        ----------
        storage_object : typing.Optional[StorageServiceV1StorageObject]

        file : typing.Optional[str]
            直接上传的文件内容（内联字节）

        presign : typing.Optional[StorageServiceV1PresignOption]

        source_file_name : typing.Optional[str]
            原文件文件名

        mime : typing.Optional[str]
            文件的MIME类型

        size : typing.Optional[str]
            文件大小（字节）

        tenant_id : typing.Optional[int]
            租户ID，0代表系统全局角色

        user_id : typing.Optional[int]
            用户ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StorageServiceV1UploadFileResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.filetransferservice.putuploadfile()
        """
        _response = self._raw_client.putuploadfile(
            storage_object=storage_object,
            file=file,
            presign=presign,
            source_file_name=source_file_name,
            mime=mime,
            size=size,
            tenant_id=tenant_id,
            user_id=user_id,
            request_options=request_options,
        )
        return _response.data


class AsyncFiletransferserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFiletransferserviceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFiletransferserviceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFiletransferserviceClient
        """
        return self._raw_client

    async def downloadfile(
        self,
        *,
        file_id: typing.Optional[int] = None,
        storage_object_bucket_name: typing.Optional[str] = None,
        storage_object_file_directory: typing.Optional[str] = None,
        storage_object_object_name: typing.Optional[str] = None,
        download_url: typing.Optional[str] = None,
        range_start: typing.Optional[str] = None,
        range_end: typing.Optional[str] = None,
        prefer_presigned_url: typing.Optional[bool] = None,
        presign_expire_seconds: typing.Optional[int] = None,
        disposition: typing.Optional[str] = None,
        accept_mime: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StorageServiceV1DownloadFileResponse:
        """
        下载文件

        Parameters
        ----------
        file_id : typing.Optional[int]

        storage_object_bucket_name : typing.Optional[str]

        storage_object_file_directory : typing.Optional[str]

        storage_object_object_name : typing.Optional[str]

        download_url : typing.Optional[str]

        range_start : typing.Optional[str]
            可选的分段下载范围（闭区间 start，开区间 end；为 0/0 表示全量）

        range_end : typing.Optional[str]

        prefer_presigned_url : typing.Optional[bool]

        presign_expire_seconds : typing.Optional[int]

        disposition : typing.Optional[str]

        accept_mime : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StorageServiceV1DownloadFileResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.filetransferservice.downloadfile()


        asyncio.run(main())
        """
        _response = await self._raw_client.downloadfile(
            file_id=file_id,
            storage_object_bucket_name=storage_object_bucket_name,
            storage_object_file_directory=storage_object_file_directory,
            storage_object_object_name=storage_object_object_name,
            download_url=download_url,
            range_start=range_start,
            range_end=range_end,
            prefer_presigned_url=prefer_presigned_url,
            presign_expire_seconds=presign_expire_seconds,
            disposition=disposition,
            accept_mime=accept_mime,
            request_options=request_options,
        )
        return _response.data

    async def postuploadfile(
        self,
        *,
        storage_object: typing.Optional[StorageServiceV1StorageObject] = OMIT,
        file: typing.Optional[str] = OMIT,
        presign: typing.Optional[StorageServiceV1PresignOption] = OMIT,
        source_file_name: typing.Optional[str] = OMIT,
        mime: typing.Optional[str] = OMIT,
        size: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[int] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StorageServiceV1UploadFileResponse:
        """
        上传文件 POST 方式

        Parameters
        ----------
        storage_object : typing.Optional[StorageServiceV1StorageObject]

        file : typing.Optional[str]
            直接上传的文件内容（内联字节）

        presign : typing.Optional[StorageServiceV1PresignOption]

        source_file_name : typing.Optional[str]
            原文件文件名

        mime : typing.Optional[str]
            文件的MIME类型

        size : typing.Optional[str]
            文件大小（字节）

        tenant_id : typing.Optional[int]
            租户ID，0代表系统全局角色

        user_id : typing.Optional[int]
            用户ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StorageServiceV1UploadFileResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.filetransferservice.postuploadfile()


        asyncio.run(main())
        """
        _response = await self._raw_client.postuploadfile(
            storage_object=storage_object,
            file=file,
            presign=presign,
            source_file_name=source_file_name,
            mime=mime,
            size=size,
            tenant_id=tenant_id,
            user_id=user_id,
            request_options=request_options,
        )
        return _response.data

    async def putuploadfile(
        self,
        *,
        storage_object: typing.Optional[StorageServiceV1StorageObject] = OMIT,
        file: typing.Optional[str] = OMIT,
        presign: typing.Optional[StorageServiceV1PresignOption] = OMIT,
        source_file_name: typing.Optional[str] = OMIT,
        mime: typing.Optional[str] = OMIT,
        size: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[int] = OMIT,
        user_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> StorageServiceV1UploadFileResponse:
        """
        上传文件 PUT 方式

        Parameters
        ----------
        storage_object : typing.Optional[StorageServiceV1StorageObject]

        file : typing.Optional[str]
            直接上传的文件内容（内联字节）

        presign : typing.Optional[StorageServiceV1PresignOption]

        source_file_name : typing.Optional[str]
            原文件文件名

        mime : typing.Optional[str]
            文件的MIME类型

        size : typing.Optional[str]
            文件大小（字节）

        tenant_id : typing.Optional[int]
            租户ID，0代表系统全局角色

        user_id : typing.Optional[int]
            用户ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StorageServiceV1UploadFileResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.filetransferservice.putuploadfile()


        asyncio.run(main())
        """
        _response = await self._raw_client.putuploadfile(
            storage_object=storage_object,
            file=file,
            presign=presign,
            source_file_name=source_file_name,
            mime=mime,
            size=size,
            tenant_id=tenant_id,
            user_id=user_id,
            request_options=request_options,
        )
        return _response.data
