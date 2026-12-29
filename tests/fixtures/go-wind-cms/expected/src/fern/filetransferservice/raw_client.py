

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.storage_service_v1download_file_response import StorageServiceV1DownloadFileResponse
from ..types.storage_service_v1presign_option import StorageServiceV1PresignOption
from ..types.storage_service_v1storage_object import StorageServiceV1StorageObject
from ..types.storage_service_v1upload_file_response import StorageServiceV1UploadFileResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawFiletransferserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> HttpResponse[StorageServiceV1DownloadFileResponse]:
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
        HttpResponse[StorageServiceV1DownloadFileResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "app/v1/file/download",
            method="GET",
            params={
                "fileId": file_id,
                "storageObject.bucketName": storage_object_bucket_name,
                "storageObject.fileDirectory": storage_object_file_directory,
                "storageObject.objectName": storage_object_object_name,
                "downloadUrl": download_url,
                "rangeStart": range_start,
                "rangeEnd": range_end,
                "preferPresignedUrl": prefer_presigned_url,
                "presignExpireSeconds": presign_expire_seconds,
                "disposition": disposition,
                "acceptMime": accept_mime,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StorageServiceV1DownloadFileResponse,
                    parse_obj_as(
                        type_=StorageServiceV1DownloadFileResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[StorageServiceV1UploadFileResponse]:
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
        HttpResponse[StorageServiceV1UploadFileResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "app/v1/file/upload",
            method="POST",
            json={
                "storageObject": convert_and_respect_annotation_metadata(
                    object_=storage_object, annotation=StorageServiceV1StorageObject, direction="write"
                ),
                "file": file,
                "presign": convert_and_respect_annotation_metadata(
                    object_=presign, annotation=StorageServiceV1PresignOption, direction="write"
                ),
                "sourceFileName": source_file_name,
                "mime": mime,
                "size": size,
                "tenantId": tenant_id,
                "userId": user_id,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StorageServiceV1UploadFileResponse,
                    parse_obj_as(
                        type_=StorageServiceV1UploadFileResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[StorageServiceV1UploadFileResponse]:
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
        HttpResponse[StorageServiceV1UploadFileResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "app/v1/file/upload",
            method="PUT",
            json={
                "storageObject": convert_and_respect_annotation_metadata(
                    object_=storage_object, annotation=StorageServiceV1StorageObject, direction="write"
                ),
                "file": file,
                "presign": convert_and_respect_annotation_metadata(
                    object_=presign, annotation=StorageServiceV1PresignOption, direction="write"
                ),
                "sourceFileName": source_file_name,
                "mime": mime,
                "size": size,
                "tenantId": tenant_id,
                "userId": user_id,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StorageServiceV1UploadFileResponse,
                    parse_obj_as(
                        type_=StorageServiceV1UploadFileResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawFiletransferserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> AsyncHttpResponse[StorageServiceV1DownloadFileResponse]:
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
        AsyncHttpResponse[StorageServiceV1DownloadFileResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "app/v1/file/download",
            method="GET",
            params={
                "fileId": file_id,
                "storageObject.bucketName": storage_object_bucket_name,
                "storageObject.fileDirectory": storage_object_file_directory,
                "storageObject.objectName": storage_object_object_name,
                "downloadUrl": download_url,
                "rangeStart": range_start,
                "rangeEnd": range_end,
                "preferPresignedUrl": prefer_presigned_url,
                "presignExpireSeconds": presign_expire_seconds,
                "disposition": disposition,
                "acceptMime": accept_mime,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StorageServiceV1DownloadFileResponse,
                    parse_obj_as(
                        type_=StorageServiceV1DownloadFileResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[StorageServiceV1UploadFileResponse]:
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
        AsyncHttpResponse[StorageServiceV1UploadFileResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "app/v1/file/upload",
            method="POST",
            json={
                "storageObject": convert_and_respect_annotation_metadata(
                    object_=storage_object, annotation=StorageServiceV1StorageObject, direction="write"
                ),
                "file": file,
                "presign": convert_and_respect_annotation_metadata(
                    object_=presign, annotation=StorageServiceV1PresignOption, direction="write"
                ),
                "sourceFileName": source_file_name,
                "mime": mime,
                "size": size,
                "tenantId": tenant_id,
                "userId": user_id,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StorageServiceV1UploadFileResponse,
                    parse_obj_as(
                        type_=StorageServiceV1UploadFileResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[StorageServiceV1UploadFileResponse]:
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
        AsyncHttpResponse[StorageServiceV1UploadFileResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "app/v1/file/upload",
            method="PUT",
            json={
                "storageObject": convert_and_respect_annotation_metadata(
                    object_=storage_object, annotation=StorageServiceV1StorageObject, direction="write"
                ),
                "file": file,
                "presign": convert_and_respect_annotation_metadata(
                    object_=presign, annotation=StorageServiceV1PresignOption, direction="write"
                ),
                "sourceFileName": source_file_name,
                "mime": mime,
                "size": size,
                "tenantId": tenant_id,
                "userId": user_id,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    StorageServiceV1UploadFileResponse,
                    parse_obj_as(
                        type_=StorageServiceV1UploadFileResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
