

import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.content_too_large_error import ContentTooLargeError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..errors.too_many_requests_error import TooManyRequestsError
from ..types.expire_type import ExpireType
from ..types.file_upload_info import FileUploadInfo
from ..types.metadata_value import MetadataValue
from ..types.project_public_key_type import ProjectPublicKeyType
from ..types.signature_type import SignatureType
from ..types.store_type import StoreType
from .types.base_upload_response import BaseUploadResponse
from .types.from_url_upload_request_check_url_duplicates import FromUrlUploadRequestCheckUrlDuplicates
from .types.from_url_upload_request_save_url_duplicates import FromUrlUploadRequestSaveUrlDuplicates
from .types.from_url_upload_response import FromUrlUploadResponse
from .types.from_url_upload_status_response import FromUrlUploadStatusResponse
from .types.multipart_file_upload_start_response import MultipartFileUploadStartResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawUploadClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> HttpResponse[BaseUploadResponse]:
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
        HttpResponse[BaseUploadResponse]
            The file was uploaded successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "base/",
            method="POST",
            data={
                "UPLOADCARE_PUB_KEY": uploadcare_pub_key,
                "UPLOADCARE_STORE": uploadcare_store,
                "metadata[{key}]": metadata_key,
                "signature": signature,
                "expire": expire,
            },
            files={
                "{filename}": filename,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BaseUploadResponse,
                    parse_obj_as(
                        type_=BaseUploadResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[MultipartFileUploadStartResponse]:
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
        HttpResponse[MultipartFileUploadStartResponse]
            Multipart upload started successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "multipart/start/",
            method="POST",
            data={
                "UPLOADCARE_PUB_KEY": uploadcare_pub_key,
                "UPLOADCARE_STORE": uploadcare_store,
                "filename": filename,
                "size": size,
                "part_size": part_size,
                "content_type": content_type,
                "metadata[{key}]": metadata_key,
                "signature": signature,
                "expire": expire,
            },
            files={},
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MultipartFileUploadStartResponse,
                    parse_obj_as(
                        type_=MultipartFileUploadStartResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def multipart_file_upload_part(
        self,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "<presigned-url-x>",
            method="PUT",
            content=request,
            headers={
                "content-type": "application/octet-stream",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def multipart_file_upload_complete(
        self,
        *,
        uploadcare_pub_key: ProjectPublicKeyType,
        uuid_: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[FileUploadInfo]:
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
        HttpResponse[FileUploadInfo]
            The file was uploaded successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "multipart/complete/",
            method="POST",
            data={
                "UPLOADCARE_PUB_KEY": uploadcare_pub_key,
                "uuid": uuid_,
            },
            files={},
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FileUploadInfo,
                    parse_obj_as(
                        type_=FileUploadInfo,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[FromUrlUploadResponse]:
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
        HttpResponse[FromUrlUploadResponse]
            Status Token or File Info of an already downloaded file.
        """
        _response = self._client_wrapper.httpx_client.request(
            "from_url/",
            method="POST",
            data={
                "pub_key": pub_key,
                "source_url": source_url,
                "store": store,
                "filename": filename,
                "check_URL_duplicates": check_url_duplicates,
                "save_URL_duplicates": save_url_duplicates,
                "metadata[{key}]": metadata_key,
                "signature": signature,
                "expire": expire,
            },
            files={},
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FromUrlUploadResponse,
                    parse_obj_as(
                        type_=FromUrlUploadResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def from_url_upload_status(
        self, *, token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FromUrlUploadStatusResponse]:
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
        HttpResponse[FromUrlUploadStatusResponse]
            Request was processed successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "from_url/status/",
            method="GET",
            params={
                "token": token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FromUrlUploadStatusResponse,
                    parse_obj_as(
                        type_=FromUrlUploadStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def file_upload_info(
        self, *, pub_key: ProjectPublicKeyType, file_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FileUploadInfo]:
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
        HttpResponse[FileUploadInfo]
            File information was retrieved successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            "info/",
            method="GET",
            params={
                "pub_key": pub_key,
                "file_id": file_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FileUploadInfo,
                    parse_obj_as(
                        type_=FileUploadInfo,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawUploadClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> AsyncHttpResponse[BaseUploadResponse]:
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
        AsyncHttpResponse[BaseUploadResponse]
            The file was uploaded successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "base/",
            method="POST",
            data={
                "UPLOADCARE_PUB_KEY": uploadcare_pub_key,
                "UPLOADCARE_STORE": uploadcare_store,
                "metadata[{key}]": metadata_key,
                "signature": signature,
                "expire": expire,
            },
            files={
                "{filename}": filename,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BaseUploadResponse,
                    parse_obj_as(
                        type_=BaseUploadResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 413:
                raise ContentTooLargeError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[MultipartFileUploadStartResponse]:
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
        AsyncHttpResponse[MultipartFileUploadStartResponse]
            Multipart upload started successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "multipart/start/",
            method="POST",
            data={
                "UPLOADCARE_PUB_KEY": uploadcare_pub_key,
                "UPLOADCARE_STORE": uploadcare_store,
                "filename": filename,
                "size": size,
                "part_size": part_size,
                "content_type": content_type,
                "metadata[{key}]": metadata_key,
                "signature": signature,
                "expire": expire,
            },
            files={},
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MultipartFileUploadStartResponse,
                    parse_obj_as(
                        type_=MultipartFileUploadStartResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def multipart_file_upload_part(
        self,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "<presigned-url-x>",
            method="PUT",
            content=request,
            headers={
                "content-type": "application/octet-stream",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def multipart_file_upload_complete(
        self,
        *,
        uploadcare_pub_key: ProjectPublicKeyType,
        uuid_: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[FileUploadInfo]:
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
        AsyncHttpResponse[FileUploadInfo]
            The file was uploaded successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "multipart/complete/",
            method="POST",
            data={
                "UPLOADCARE_PUB_KEY": uploadcare_pub_key,
                "uuid": uuid_,
            },
            files={},
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FileUploadInfo,
                    parse_obj_as(
                        type_=FileUploadInfo,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[FromUrlUploadResponse]:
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
        AsyncHttpResponse[FromUrlUploadResponse]
            Status Token or File Info of an already downloaded file.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "from_url/",
            method="POST",
            data={
                "pub_key": pub_key,
                "source_url": source_url,
                "store": store,
                "filename": filename,
                "check_URL_duplicates": check_url_duplicates,
                "save_URL_duplicates": save_url_duplicates,
                "metadata[{key}]": metadata_key,
                "signature": signature,
                "expire": expire,
            },
            files={},
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FromUrlUploadResponse,
                    parse_obj_as(
                        type_=FromUrlUploadResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def from_url_upload_status(
        self, *, token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FromUrlUploadStatusResponse]:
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
        AsyncHttpResponse[FromUrlUploadStatusResponse]
            Request was processed successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "from_url/status/",
            method="GET",
            params={
                "token": token,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FromUrlUploadStatusResponse,
                    parse_obj_as(
                        type_=FromUrlUploadStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def file_upload_info(
        self, *, pub_key: ProjectPublicKeyType, file_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FileUploadInfo]:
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
        AsyncHttpResponse[FileUploadInfo]
            File information was retrieved successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "info/",
            method="GET",
            params={
                "pub_key": pub_key,
                "file_id": file_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FileUploadInfo,
                    parse_obj_as(
                        type_=FileUploadInfo,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
