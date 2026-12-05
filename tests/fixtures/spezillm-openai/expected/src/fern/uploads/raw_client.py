

import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.upload import Upload
from ..types.upload_part import UploadPart
from .types.create_upload_request_purpose import CreateUploadRequestPurpose
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawUploadsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_upload(
        self,
        *,
        filename: str,
        purpose: CreateUploadRequestPurpose,
        bytes: int,
        mime_type: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Upload]:
        """
        Parameters
        ----------
        filename : str
            The name of the file to upload.

        purpose : CreateUploadRequestPurpose
            The intended purpose of the uploaded file.

            See the [documentation on File purposes](/docs/api-reference/files/create#files-create-purpose).

        bytes : int
            The number of bytes in the file you are uploading.

        mime_type : str
            The MIME type of the file.

            This must fall within the supported MIME types for your file purpose. See the supported MIME types for assistants and vision.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Upload]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "uploads",
            method="POST",
            json={
                "filename": filename,
                "purpose": purpose,
                "bytes": bytes,
                "mime_type": mime_type,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Upload,
                    parse_obj_as(
                        type_=Upload,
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

    def cancel_upload(
        self, upload_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Upload]:
        """
        Parameters
        ----------
        upload_id : str
            The ID of the Upload.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Upload]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"uploads/{encode_path_param(upload_id)}/cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Upload,
                    parse_obj_as(
                        type_=Upload,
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

    def complete_upload(
        self,
        upload_id: str,
        *,
        part_ids: typing.Sequence[str],
        md5: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Upload]:
        """
        Parameters
        ----------
        upload_id : str
            The ID of the Upload.

        part_ids : typing.Sequence[str]
            The ordered list of Part IDs.

        md5 : typing.Optional[str]
            The optional md5 checksum for the file contents to verify if the bytes uploaded matches what you expect.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Upload]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"uploads/{encode_path_param(upload_id)}/complete",
            method="POST",
            json={
                "part_ids": part_ids,
                "md5": md5,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Upload,
                    parse_obj_as(
                        type_=Upload,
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

    def add_upload_part(
        self, upload_id: str, *, data: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UploadPart]:
        """
        Parameters
        ----------
        upload_id : str
            The ID of the Upload.

        data : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UploadPart]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"uploads/{encode_path_param(upload_id)}/parts",
            method="POST",
            data={},
            files={
                "data": data,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UploadPart,
                    parse_obj_as(
                        type_=UploadPart,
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


class AsyncRawUploadsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_upload(
        self,
        *,
        filename: str,
        purpose: CreateUploadRequestPurpose,
        bytes: int,
        mime_type: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Upload]:
        """
        Parameters
        ----------
        filename : str
            The name of the file to upload.

        purpose : CreateUploadRequestPurpose
            The intended purpose of the uploaded file.

            See the [documentation on File purposes](/docs/api-reference/files/create#files-create-purpose).

        bytes : int
            The number of bytes in the file you are uploading.

        mime_type : str
            The MIME type of the file.

            This must fall within the supported MIME types for your file purpose. See the supported MIME types for assistants and vision.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Upload]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "uploads",
            method="POST",
            json={
                "filename": filename,
                "purpose": purpose,
                "bytes": bytes,
                "mime_type": mime_type,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Upload,
                    parse_obj_as(
                        type_=Upload,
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

    async def cancel_upload(
        self, upload_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Upload]:
        """
        Parameters
        ----------
        upload_id : str
            The ID of the Upload.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Upload]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"uploads/{encode_path_param(upload_id)}/cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Upload,
                    parse_obj_as(
                        type_=Upload,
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

    async def complete_upload(
        self,
        upload_id: str,
        *,
        part_ids: typing.Sequence[str],
        md5: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Upload]:
        """
        Parameters
        ----------
        upload_id : str
            The ID of the Upload.

        part_ids : typing.Sequence[str]
            The ordered list of Part IDs.

        md5 : typing.Optional[str]
            The optional md5 checksum for the file contents to verify if the bytes uploaded matches what you expect.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Upload]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"uploads/{encode_path_param(upload_id)}/complete",
            method="POST",
            json={
                "part_ids": part_ids,
                "md5": md5,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Upload,
                    parse_obj_as(
                        type_=Upload,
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

    async def add_upload_part(
        self, upload_id: str, *, data: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UploadPart]:
        """
        Parameters
        ----------
        upload_id : str
            The ID of the Upload.

        data : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UploadPart]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"uploads/{encode_path_param(upload_id)}/parts",
            method="POST",
            data={},
            files={
                "data": data,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UploadPart,
                    parse_obj_as(
                        type_=UploadPart,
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
