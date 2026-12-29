

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.expire_type import ExpireType
from ..types.file_upload_info import FileUploadInfo
from ..types.metadata_value import MetadataValue
from ..types.project_public_key_type import ProjectPublicKeyType
from ..types.signature_type import SignatureType
from ..types.store_type import StoreType
from .raw_client import AsyncRawUploadClient, RawUploadClient
from .types.base_upload_response import BaseUploadResponse
from .types.from_url_upload_request_check_url_duplicates import FromUrlUploadRequestCheckUrlDuplicates
from .types.from_url_upload_request_save_url_duplicates import FromUrlUploadRequestSaveUrlDuplicates
from .types.from_url_upload_response import FromUrlUploadResponse
from .types.from_url_upload_status_response import FromUrlUploadStatusResponse
from .types.multipart_file_upload_start_response import MultipartFileUploadStartResponse


OMIT = typing.cast(typing.Any, ...)


class UploadClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUploadClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUploadClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUploadClient
        """
        return self._raw_client

    def base_upload(
        self,
        *,
        uploadcare_pub_key: ProjectPublicKeyType,
        filename: typing.List[core.File],
        uploadcare_store: typing.Optional[StoreType] = OMIT,
        metadata_key: typing.Optional[MetadataValue] = OMIT,
        signature: typing.Optional[SignatureType] = OMIT,
        expire: typing.Optional[ExpireType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BaseUploadResponse:
        """
        Direct file uploads comply with the [RFC 7578](https://www.rfc-editor.org/rfc/rfc7578) standard.
        In other words, you can perform a direct upload by making an HTTP POST request with the Content-Type
        header set to `multipart/form-data`.

        **Note**: Direct file uploads support files smaller than 100 megabytes only.
        If you would like to upload larger files, please use [Multipart Uploads](/api-refs/upload-api/#operation/multipartFileUploadStart) instead.

        File upload example with curl:

        ```
        curl -F "UPLOADCARE_PUB_KEY=YOUR_PUBLIC_KEY" -F "my_file.jpg=@my_file.jpg" "https://upload.uploadcare.com/base/"
        ```

        Parameters
        ----------
        uploadcare_pub_key : ProjectPublicKeyType

        filename : typing.List[core.File]
            See core.File for more documentation

        uploadcare_store : typing.Optional[StoreType]

        metadata_key : typing.Optional[MetadataValue]

        signature : typing.Optional[SignatureType]

        expire : typing.Optional[ExpireType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BaseUploadResponse
            The file was uploaded successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.upload.base_upload(
            uploadcare_pub_key="caa9d29da887ee88ffe6",
        )
        """
        _response = self._raw_client.base_upload(
            uploadcare_pub_key=uploadcare_pub_key,
            filename=filename,
            uploadcare_store=uploadcare_store,
            metadata_key=metadata_key,
            signature=signature,
            expire=expire,
            request_options=request_options,
        )
        return _response.data

    def multipart_file_upload_start(
        self,
        *,
        uploadcare_pub_key: ProjectPublicKeyType,
        filename: str,
        size: int,
        content_type: str,
        uploadcare_store: typing.Optional[StoreType] = OMIT,
        part_size: typing.Optional[int] = OMIT,
        metadata_key: typing.Optional[MetadataValue] = OMIT,
        signature: typing.Optional[SignatureType] = OMIT,
        expire: typing.Optional[ExpireType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MultipartFileUploadStartResponse:
        """
        Multipart uploads should be used if you need to upload files larger than 100 megabytes or if you want to
        explicitly trigger [AWS S3 Transfer Acceleration](https://aws.amazon.com/s3/transfer-acceleration/).
        When you use Multipart Uploads your files go straight to AWS S3 bypassing our upload instances.

        To upload large files, 3 requests are sent in sequence:
        1. `/multipart/start/`
        2. `<presigned-url-x>`
        3. `/multipart/complete/`.

        **Note**: Multipart uploads support files larger than 10 megabytes only.

        Parameters
        ----------
        uploadcare_pub_key : ProjectPublicKeyType

        filename : str
            Original file name of the uploaded file

        size : int
            Precise file size of the uploaded file (in bytes).
            **Note**: The size should not exceed max file size cap for your project.

        content_type : str
            File's MIME-type.

        uploadcare_store : typing.Optional[StoreType]

        part_size : typing.Optional[int]
            Multipart Uploads expect that you will split the uploaded file into equally sized
            parts (except for the last part) and then will upload them to AWS S3 (possibly in parallel).
            By default, we assume that you will upload the files in 5 megabyte chunks,
            so we return a list of presigned AWS S3 URLs accordingly.
            If you intend to upload large files (for example, larger than a gigabyte),
            we recommend to bump the part size and to pass the expected chunk size
            to us as a value of the `part_size` parameter (in bytes).

        metadata_key : typing.Optional[MetadataValue]

        signature : typing.Optional[SignatureType]

        expire : typing.Optional[ExpireType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MultipartFileUploadStartResponse
            Multipart upload started successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.upload.multipart_file_upload_start(
            uploadcare_pub_key="caa9d29da887ee88ffe6",
            filename="filename",
            size=1,
            content_type="content_type",
        )
        """
        _response = self._raw_client.multipart_file_upload_start(
            uploadcare_pub_key=uploadcare_pub_key,
            filename=filename,
            size=size,
            content_type=content_type,
            uploadcare_store=uploadcare_store,
            part_size=part_size,
            metadata_key=metadata_key,
            signature=signature,
            expire=expire,
            request_options=request_options,
        )
        return _response.data

    def multipart_file_upload_part(
        self,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The second phase is about uploading the file parts to the presigned upload URLs returned from the
        `/multipart/start/` endpoint.

        Each uploaded part should be at least 5 MiB (5242880 bytes) in size except for the last one, which can be smaller.
        You can upload the file parts in parallel provided that the byte order stays unchanged.

        **Note**: You MUST define `Content-Type` header for your data.

        Parameters
        ----------
        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.upload.multipart_file_upload_part()
        """
        _response = self._raw_client.multipart_file_upload_part(request=request, request_options=request_options)
        return _response.data

    def multipart_file_upload_complete(
        self,
        *,
        uploadcare_pub_key: ProjectPublicKeyType,
        uuid_: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FileUploadInfo:
        """
        Once all the file parts have been uploaded successfully, complete the
        upload session to assemble all the file parts into a single resulting file.

        Parameters
        ----------
        uploadcare_pub_key : ProjectPublicKeyType

        uuid_ : str
            File's UUID from the `/multipart/start/` endpoint.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FileUploadInfo
            The file was uploaded successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.upload.multipart_file_upload_complete(
            uploadcare_pub_key="caa9d29da887ee88ffe6",
            uuid_="uuid",
        )
        """
        _response = self._raw_client.multipart_file_upload_complete(
            uploadcare_pub_key=uploadcare_pub_key, uuid_=uuid_, request_options=request_options
        )
        return _response.data

    def from_url_upload(
        self,
        *,
        pub_key: ProjectPublicKeyType,
        source_url: str,
        store: typing.Optional[StoreType] = OMIT,
        filename: typing.Optional[str] = OMIT,
        check_url_duplicates: typing.Optional[FromUrlUploadRequestCheckUrlDuplicates] = OMIT,
        save_url_duplicates: typing.Optional[FromUrlUploadRequestSaveUrlDuplicates] = OMIT,
        metadata_key: typing.Optional[MetadataValue] = OMIT,
        signature: typing.Optional[SignatureType] = OMIT,
        expire: typing.Optional[ExpireType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FromUrlUploadResponse:
        """
        Uploadcare can fetch a file from a publicly available URL and then automatically upload the
        fetched file to your project.

        #### Upload tokens
        Requests to the endpoint return a JSON dictionary with a `token` that can be further used
        to [check the status](/api-refs/upload-api/#operation/fromURLUploadStatus) of the upload
        request.

        **Note:** The token is not a file ID and can't be used to address the file directly.
        The actual file ID should be retrieved by calling the `/from_url/status/` endpoint.

        #### Duplicates prevention
        By default, every call to the `/from_url/` endpoint with the same `source_url` results in
        a new upload leading to file duplication.

        If you would like Uploadcare to keep track of the requested URLs and avoid the duplicate
        uploads, pass the `save_URL_duplicates` and `check_URL_duplicates` parameters described below.

        Parameters
        ----------
        pub_key : ProjectPublicKeyType

        source_url : str
            Source URL of the file to fetch and upload.

            **Note**: The URL should point to a resource publicly available via HTTP/HTTPS.

        store : typing.Optional[StoreType]

        filename : typing.Optional[str]
            Sets the file name of the resource fetched from the source URL.
            If not defined, the file name is obtained from either HTTP
            response headers or the `source_url`'s path.

            **Note:** The filename will be sanitized to only contain the following symbols:
            `abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._`.

        check_url_duplicates : typing.Optional[FromUrlUploadRequestCheckUrlDuplicates]
            If set to "1", enables the `source_url` duplicates prevention.
            Specifically, if the `source_url` had already been fetched and uploaded previously,
            this request will return information about the already uploaded file.

        save_url_duplicates : typing.Optional[FromUrlUploadRequestSaveUrlDuplicates]
            Determines if the requested `source_url` should be kept in the history of
            fetched/uploaded URLs. If the value is not defined explicitly, it is set
            to the value of the `check_URL_duplicates` parameter.

        metadata_key : typing.Optional[MetadataValue]

        signature : typing.Optional[SignatureType]

        expire : typing.Optional[ExpireType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FromUrlUploadResponse
            Status Token or File Info of an already downloaded file.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.upload.from_url_upload(
            pub_key="caa9d29da887ee88ffe6",
            source_url="source_url",
        )
        """
        _response = self._raw_client.from_url_upload(
            pub_key=pub_key,
            source_url=source_url,
            store=store,
            filename=filename,
            check_url_duplicates=check_url_duplicates,
            save_url_duplicates=save_url_duplicates,
            metadata_key=metadata_key,
            signature=signature,
            expire=expire,
            request_options=request_options,
        )
        return _response.data

    def from_url_upload_status(
        self, *, token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> FromUrlUploadStatusResponse:
        """
        The endpoint notifies about the progress of the task by changing the value of the `status` field:
          * the field is set to `waiting` initially
          * once the system starts processing the request, the field is set to `progress`
          * if the file is fetched and uploaded successfully, the `status` field is set to `success`
            and the endpoint returns a JSON object holding information about the uploaded file
          * if the system fails to fetch/upload the file, the `status` field is set to `error` and
            the `error` field is set to the cause of the error.

        Parameters
        ----------
        token : str
            Token returned by the `/from_url/` endpoint that identifies a request to fetch/upload a file from a URL.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FromUrlUploadStatusResponse
            Request was processed successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.upload.from_url_upload_status(
            token="945ebb27-1fd6-46c6-a859-b9893712d650",
        )
        """
        _response = self._raw_client.from_url_upload_status(token=token, request_options=request_options)
        return _response.data

    def file_upload_info(
        self, *, pub_key: ProjectPublicKeyType, file_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> FileUploadInfo:
        """
        Returns a JSON object with information about an uploaded file (file size, MIME type, metadata, etc).

        Parameters
        ----------
        pub_key : ProjectPublicKeyType

        file_id : str
            File's unique ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FileUploadInfo
            File information was retrieved successfully.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.upload.file_upload_info(
            pub_key="caa9d29da887ee88ffe6",
            file_id="67947755-1584-4e3f-902b-d4e2bf76a841",
        )
        """
        _response = self._raw_client.file_upload_info(pub_key=pub_key, file_id=file_id, request_options=request_options)
        return _response.data


class AsyncUploadClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUploadClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUploadClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUploadClient
        """
        return self._raw_client

    async def base_upload(
        self,
        *,
        uploadcare_pub_key: ProjectPublicKeyType,
        filename: typing.List[core.File],
        uploadcare_store: typing.Optional[StoreType] = OMIT,
        metadata_key: typing.Optional[MetadataValue] = OMIT,
        signature: typing.Optional[SignatureType] = OMIT,
        expire: typing.Optional[ExpireType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BaseUploadResponse:
        """
        Direct file uploads comply with the [RFC 7578](https://www.rfc-editor.org/rfc/rfc7578) standard.
        In other words, you can perform a direct upload by making an HTTP POST request with the Content-Type
        header set to `multipart/form-data`.

        **Note**: Direct file uploads support files smaller than 100 megabytes only.
        If you would like to upload larger files, please use [Multipart Uploads](/api-refs/upload-api/#operation/multipartFileUploadStart) instead.

        File upload example with curl:

        ```
        curl -F "UPLOADCARE_PUB_KEY=YOUR_PUBLIC_KEY" -F "my_file.jpg=@my_file.jpg" "https://upload.uploadcare.com/base/"
        ```

        Parameters
        ----------
        uploadcare_pub_key : ProjectPublicKeyType

        filename : typing.List[core.File]
            See core.File for more documentation

        uploadcare_store : typing.Optional[StoreType]

        metadata_key : typing.Optional[MetadataValue]

        signature : typing.Optional[SignatureType]

        expire : typing.Optional[ExpireType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BaseUploadResponse
            The file was uploaded successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.upload.base_upload(
                uploadcare_pub_key="caa9d29da887ee88ffe6",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.base_upload(
            uploadcare_pub_key=uploadcare_pub_key,
            filename=filename,
            uploadcare_store=uploadcare_store,
            metadata_key=metadata_key,
            signature=signature,
            expire=expire,
            request_options=request_options,
        )
        return _response.data

    async def multipart_file_upload_start(
        self,
        *,
        uploadcare_pub_key: ProjectPublicKeyType,
        filename: str,
        size: int,
        content_type: str,
        uploadcare_store: typing.Optional[StoreType] = OMIT,
        part_size: typing.Optional[int] = OMIT,
        metadata_key: typing.Optional[MetadataValue] = OMIT,
        signature: typing.Optional[SignatureType] = OMIT,
        expire: typing.Optional[ExpireType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MultipartFileUploadStartResponse:
        """
        Multipart uploads should be used if you need to upload files larger than 100 megabytes or if you want to
        explicitly trigger [AWS S3 Transfer Acceleration](https://aws.amazon.com/s3/transfer-acceleration/).
        When you use Multipart Uploads your files go straight to AWS S3 bypassing our upload instances.

        To upload large files, 3 requests are sent in sequence:
        1. `/multipart/start/`
        2. `<presigned-url-x>`
        3. `/multipart/complete/`.

        **Note**: Multipart uploads support files larger than 10 megabytes only.

        Parameters
        ----------
        uploadcare_pub_key : ProjectPublicKeyType

        filename : str
            Original file name of the uploaded file

        size : int
            Precise file size of the uploaded file (in bytes).
            **Note**: The size should not exceed max file size cap for your project.

        content_type : str
            File's MIME-type.

        uploadcare_store : typing.Optional[StoreType]

        part_size : typing.Optional[int]
            Multipart Uploads expect that you will split the uploaded file into equally sized
            parts (except for the last part) and then will upload them to AWS S3 (possibly in parallel).
            By default, we assume that you will upload the files in 5 megabyte chunks,
            so we return a list of presigned AWS S3 URLs accordingly.
            If you intend to upload large files (for example, larger than a gigabyte),
            we recommend to bump the part size and to pass the expected chunk size
            to us as a value of the `part_size` parameter (in bytes).

        metadata_key : typing.Optional[MetadataValue]

        signature : typing.Optional[SignatureType]

        expire : typing.Optional[ExpireType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MultipartFileUploadStartResponse
            Multipart upload started successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.upload.multipart_file_upload_start(
                uploadcare_pub_key="caa9d29da887ee88ffe6",
                filename="filename",
                size=1,
                content_type="content_type",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.multipart_file_upload_start(
            uploadcare_pub_key=uploadcare_pub_key,
            filename=filename,
            size=size,
            content_type=content_type,
            uploadcare_store=uploadcare_store,
            part_size=part_size,
            metadata_key=metadata_key,
            signature=signature,
            expire=expire,
            request_options=request_options,
        )
        return _response.data

    async def multipart_file_upload_part(
        self,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        The second phase is about uploading the file parts to the presigned upload URLs returned from the
        `/multipart/start/` endpoint.

        Each uploaded part should be at least 5 MiB (5242880 bytes) in size except for the last one, which can be smaller.
        You can upload the file parts in parallel provided that the byte order stays unchanged.

        **Note**: You MUST define `Content-Type` header for your data.

        Parameters
        ----------
        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.upload.multipart_file_upload_part()


        asyncio.run(main())
        """
        _response = await self._raw_client.multipart_file_upload_part(request=request, request_options=request_options)
        return _response.data

    async def multipart_file_upload_complete(
        self,
        *,
        uploadcare_pub_key: ProjectPublicKeyType,
        uuid_: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FileUploadInfo:
        """
        Once all the file parts have been uploaded successfully, complete the
        upload session to assemble all the file parts into a single resulting file.

        Parameters
        ----------
        uploadcare_pub_key : ProjectPublicKeyType

        uuid_ : str
            File's UUID from the `/multipart/start/` endpoint.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FileUploadInfo
            The file was uploaded successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.upload.multipart_file_upload_complete(
                uploadcare_pub_key="caa9d29da887ee88ffe6",
                uuid_="uuid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.multipart_file_upload_complete(
            uploadcare_pub_key=uploadcare_pub_key, uuid_=uuid_, request_options=request_options
        )
        return _response.data

    async def from_url_upload(
        self,
        *,
        pub_key: ProjectPublicKeyType,
        source_url: str,
        store: typing.Optional[StoreType] = OMIT,
        filename: typing.Optional[str] = OMIT,
        check_url_duplicates: typing.Optional[FromUrlUploadRequestCheckUrlDuplicates] = OMIT,
        save_url_duplicates: typing.Optional[FromUrlUploadRequestSaveUrlDuplicates] = OMIT,
        metadata_key: typing.Optional[MetadataValue] = OMIT,
        signature: typing.Optional[SignatureType] = OMIT,
        expire: typing.Optional[ExpireType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> FromUrlUploadResponse:
        """
        Uploadcare can fetch a file from a publicly available URL and then automatically upload the
        fetched file to your project.

        #### Upload tokens
        Requests to the endpoint return a JSON dictionary with a `token` that can be further used
        to [check the status](/api-refs/upload-api/#operation/fromURLUploadStatus) of the upload
        request.

        **Note:** The token is not a file ID and can't be used to address the file directly.
        The actual file ID should be retrieved by calling the `/from_url/status/` endpoint.

        #### Duplicates prevention
        By default, every call to the `/from_url/` endpoint with the same `source_url` results in
        a new upload leading to file duplication.

        If you would like Uploadcare to keep track of the requested URLs and avoid the duplicate
        uploads, pass the `save_URL_duplicates` and `check_URL_duplicates` parameters described below.

        Parameters
        ----------
        pub_key : ProjectPublicKeyType

        source_url : str
            Source URL of the file to fetch and upload.

            **Note**: The URL should point to a resource publicly available via HTTP/HTTPS.

        store : typing.Optional[StoreType]

        filename : typing.Optional[str]
            Sets the file name of the resource fetched from the source URL.
            If not defined, the file name is obtained from either HTTP
            response headers or the `source_url`'s path.

            **Note:** The filename will be sanitized to only contain the following symbols:
            `abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._`.

        check_url_duplicates : typing.Optional[FromUrlUploadRequestCheckUrlDuplicates]
            If set to "1", enables the `source_url` duplicates prevention.
            Specifically, if the `source_url` had already been fetched and uploaded previously,
            this request will return information about the already uploaded file.

        save_url_duplicates : typing.Optional[FromUrlUploadRequestSaveUrlDuplicates]
            Determines if the requested `source_url` should be kept in the history of
            fetched/uploaded URLs. If the value is not defined explicitly, it is set
            to the value of the `check_URL_duplicates` parameter.

        metadata_key : typing.Optional[MetadataValue]

        signature : typing.Optional[SignatureType]

        expire : typing.Optional[ExpireType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FromUrlUploadResponse
            Status Token or File Info of an already downloaded file.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.upload.from_url_upload(
                pub_key="caa9d29da887ee88ffe6",
                source_url="source_url",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.from_url_upload(
            pub_key=pub_key,
            source_url=source_url,
            store=store,
            filename=filename,
            check_url_duplicates=check_url_duplicates,
            save_url_duplicates=save_url_duplicates,
            metadata_key=metadata_key,
            signature=signature,
            expire=expire,
            request_options=request_options,
        )
        return _response.data

    async def from_url_upload_status(
        self, *, token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> FromUrlUploadStatusResponse:
        """
        The endpoint notifies about the progress of the task by changing the value of the `status` field:
          * the field is set to `waiting` initially
          * once the system starts processing the request, the field is set to `progress`
          * if the file is fetched and uploaded successfully, the `status` field is set to `success`
            and the endpoint returns a JSON object holding information about the uploaded file
          * if the system fails to fetch/upload the file, the `status` field is set to `error` and
            the `error` field is set to the cause of the error.

        Parameters
        ----------
        token : str
            Token returned by the `/from_url/` endpoint that identifies a request to fetch/upload a file from a URL.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FromUrlUploadStatusResponse
            Request was processed successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.upload.from_url_upload_status(
                token="945ebb27-1fd6-46c6-a859-b9893712d650",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.from_url_upload_status(token=token, request_options=request_options)
        return _response.data

    async def file_upload_info(
        self, *, pub_key: ProjectPublicKeyType, file_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> FileUploadInfo:
        """
        Returns a JSON object with information about an uploaded file (file size, MIME type, metadata, etc).

        Parameters
        ----------
        pub_key : ProjectPublicKeyType

        file_id : str
            File's unique ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FileUploadInfo
            File information was retrieved successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.upload.file_upload_info(
                pub_key="caa9d29da887ee88ffe6",
                file_id="67947755-1584-4e3f-902b-d4e2bf76a841",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.file_upload_info(
            pub_key=pub_key, file_id=file_id, request_options=request_options
        )
        return _response.data
