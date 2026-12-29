

import json
import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param, jsonable_encoder
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.not_found_error import NotFoundError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.basic_result import BasicResult
from ..types.id_result import IdResult
from ..types.share_properties import ShareProperties
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSharesUploadClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def sec_upload_post(
        self,
        *,
        meta: typing.Optional[ShareProperties] = OMIT,
        file: typing.Optional[typing.List[core.File]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[IdResult]:
        """
        Allows to create a new share by uploading data using
        `multipart/form-data` requests. All requests must have content
        type `multipart/form-data`.

        All parts of a `multipart/form-data` request are treated as
        files except if one with name *"meta"* is found. This is
        expected to contain a JSON structure with the metadata
        (validity, password etc). If this is missing, default values
        will be used. All other parts are added as files to the new
        share. It is allowed to send only a "meta" part or even an
        empty body. In these cases the new share will be created
        without files..

        If this route is at `/alias/` a `Sharry-Alias` header is
        required.

        Parameters
        ----------
        meta : typing.Optional[ShareProperties]

        file : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[IdResult]
            Ok
        """
        _response = self._client_wrapper.httpx_client.request(
            "sec/upload",
            method="POST",
            data={
                "meta": json.dumps(jsonable_encoder(meta)) if meta is not OMIT else OMIT,
            },
            files={
                **({"file": file} if file is not None else {}),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IdResult,
                    parse_obj_as(
                        type_=IdResult,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def sec_upload_new_post(
        self,
        *,
        validity: int,
        max_views: int,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[IdResult]:
        """
        This endpoint allows to only upload json data to create a new
        empty share.

        The same thing can be achieved by using `multipart/form-data`
        requests to the `/sec/upload` endpoint containing only one part
        named "meta". But this endpoint may be more convenient to use.

        If this route is at `/alias/` a `Sharry-Alias` header is
        required.

        Parameters
        ----------
        validity : int

        max_views : int

        name : typing.Optional[str]

        description : typing.Optional[str]

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[IdResult]
            Ok
        """
        _response = self._client_wrapper.httpx_client.request(
            "sec/upload/new",
            method="POST",
            json={
                "name": name,
                "validity": validity,
                "description": description,
                "maxViews": max_views,
                "password": password,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IdResult,
                    parse_obj_as(
                        type_=IdResult,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def sec_upload_id_files_add(
        self,
        id: str,
        *,
        file: typing.Optional[typing.List[core.File]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BasicResult]:
        """
        This endpoint can be used to add more files to an existing
        share. It must be a `multipart/form-data` request, where each
        part results in a new file added to the share.

        If this route is at `/alias/` a `Sharry-Alias` header is
        required.

        Parameters
        ----------
        id : str
            A share identifier

        file : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[BasicResult]
            Ok
        """
        _response = self._client_wrapper.httpx_client.request(
            f"sec/upload/{encode_path_param(id)}/files/add",
            method="POST",
            data={},
            files={
                **({"file": file} if file is not None else {}),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BasicResult,
                    parse_obj_as(
                        type_=BasicResult,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def sec_upload_id_files_tus_post(
        self,
        id: str,
        *,
        upload_length: int,
        sharry_file_name: typing.Optional[str] = None,
        sharry_file_type: typing.Optional[str] = None,
        sharry_file_length: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Create a new (empty) file via tus' *creation* extension.

        This follows the tus protocol, but uses different headers for
        transporting the filename and filetype. While the tus protocol
        defines a `Upload-Metadata` header, what it can contain is not
        specified. It requires custom negotiation between server and
        client, so we can as well use different headers that are
        easier to read and write:

        - `Sharry-File-Name` specifies the filename (percent-encoded)
        - `Sharry-File-Type` specifies the content type
        - `Sharry-File-Length` can be used to specifiy the total
          length in bytes. If not found `Upload-Length` is used.

        The total length must be specified, name and content type are
        optional.

        Please see the
        [protocol](https://tus.io/protocols/resumable-upload.html)
        specification for more details.

        Parameters
        ----------
        id : str
            A share identifier

        upload_length : int

        sharry_file_name : typing.Optional[str]

        sharry_file_type : typing.Optional[str]

        sharry_file_length : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"sec/upload/{encode_path_param(id)}/files/tus",
            method="POST",
            headers={
                "Sharry-File-Name": str(sharry_file_name) if sharry_file_name is not None else None,
                "Sharry-File-Type": str(sharry_file_type) if sharry_file_type is not None else None,
                "Sharry-File-Length": str(sharry_file_length) if sharry_file_length is not None else None,
                "Upload-Length": str(upload_length) if upload_length is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def sec_upload_id_files_tus_fid_patch(
        self, id: str, fid: str, *, upload_offset: int, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Endpoint for receiving the binary data belonging to a file.
        The file must have been created before using a POST request to
        the parent path url.

        The `Upload-Offset` header must be specified, it may be set to
        `0`.

        You may also use the `POST` method instead.

        Please see the
        [protocol](https://tus.io/protocols/resumable-upload.html)
        specification for more details.

        Parameters
        ----------
        id : str
            A share identifier

        fid : str
            A file identifier

        upload_offset : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"sec/upload/{encode_path_param(id)}/files/tus/{encode_path_param(fid)}",
            method="PATCH",
            headers={
                "Upload-Offset": str(upload_offset) if upload_offset is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    def sec_upload_id_files_tus_fid_head(
        self, id: str, fid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Returns the upload status of the file. Returns the total
        expected length and the number of bytes that have really been
        saved. This is used by clients to determine the next
        `Upload-Offset` to use.

        Please see the
        [protocol](https://tus.io/protocols/resumable-upload.html)
        specification for more details.

        Parameters
        ----------
        id : str
            A share identifier

        fid : str
            A file identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"sec/upload/{encode_path_param(id)}/files/tus/{encode_path_param(fid)}",
            method="HEAD",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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


class AsyncRawSharesUploadClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def sec_upload_post(
        self,
        *,
        meta: typing.Optional[ShareProperties] = OMIT,
        file: typing.Optional[typing.List[core.File]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[IdResult]:
        """
        Allows to create a new share by uploading data using
        `multipart/form-data` requests. All requests must have content
        type `multipart/form-data`.

        All parts of a `multipart/form-data` request are treated as
        files except if one with name *"meta"* is found. This is
        expected to contain a JSON structure with the metadata
        (validity, password etc). If this is missing, default values
        will be used. All other parts are added as files to the new
        share. It is allowed to send only a "meta" part or even an
        empty body. In these cases the new share will be created
        without files..

        If this route is at `/alias/` a `Sharry-Alias` header is
        required.

        Parameters
        ----------
        meta : typing.Optional[ShareProperties]

        file : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[IdResult]
            Ok
        """
        _response = await self._client_wrapper.httpx_client.request(
            "sec/upload",
            method="POST",
            data={
                "meta": json.dumps(jsonable_encoder(meta)) if meta is not OMIT else OMIT,
            },
            files={
                **({"file": file} if file is not None else {}),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IdResult,
                    parse_obj_as(
                        type_=IdResult,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def sec_upload_new_post(
        self,
        *,
        validity: int,
        max_views: int,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[IdResult]:
        """
        This endpoint allows to only upload json data to create a new
        empty share.

        The same thing can be achieved by using `multipart/form-data`
        requests to the `/sec/upload` endpoint containing only one part
        named "meta". But this endpoint may be more convenient to use.

        If this route is at `/alias/` a `Sharry-Alias` header is
        required.

        Parameters
        ----------
        validity : int

        max_views : int

        name : typing.Optional[str]

        description : typing.Optional[str]

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[IdResult]
            Ok
        """
        _response = await self._client_wrapper.httpx_client.request(
            "sec/upload/new",
            method="POST",
            json={
                "name": name,
                "validity": validity,
                "description": description,
                "maxViews": max_views,
                "password": password,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    IdResult,
                    parse_obj_as(
                        type_=IdResult,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def sec_upload_id_files_add(
        self,
        id: str,
        *,
        file: typing.Optional[typing.List[core.File]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BasicResult]:
        """
        This endpoint can be used to add more files to an existing
        share. It must be a `multipart/form-data` request, where each
        part results in a new file added to the share.

        If this route is at `/alias/` a `Sharry-Alias` header is
        required.

        Parameters
        ----------
        id : str
            A share identifier

        file : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[BasicResult]
            Ok
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"sec/upload/{encode_path_param(id)}/files/add",
            method="POST",
            data={},
            files={
                **({"file": file} if file is not None else {}),
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BasicResult,
                    parse_obj_as(
                        type_=BasicResult,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def sec_upload_id_files_tus_post(
        self,
        id: str,
        *,
        upload_length: int,
        sharry_file_name: typing.Optional[str] = None,
        sharry_file_type: typing.Optional[str] = None,
        sharry_file_length: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Create a new (empty) file via tus' *creation* extension.

        This follows the tus protocol, but uses different headers for
        transporting the filename and filetype. While the tus protocol
        defines a `Upload-Metadata` header, what it can contain is not
        specified. It requires custom negotiation between server and
        client, so we can as well use different headers that are
        easier to read and write:

        - `Sharry-File-Name` specifies the filename (percent-encoded)
        - `Sharry-File-Type` specifies the content type
        - `Sharry-File-Length` can be used to specifiy the total
          length in bytes. If not found `Upload-Length` is used.

        The total length must be specified, name and content type are
        optional.

        Please see the
        [protocol](https://tus.io/protocols/resumable-upload.html)
        specification for more details.

        Parameters
        ----------
        id : str
            A share identifier

        upload_length : int

        sharry_file_name : typing.Optional[str]

        sharry_file_type : typing.Optional[str]

        sharry_file_length : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"sec/upload/{encode_path_param(id)}/files/tus",
            method="POST",
            headers={
                "Sharry-File-Name": str(sharry_file_name) if sharry_file_name is not None else None,
                "Sharry-File-Type": str(sharry_file_type) if sharry_file_type is not None else None,
                "Sharry-File-Length": str(sharry_file_length) if sharry_file_length is not None else None,
                "Upload-Length": str(upload_length) if upload_length is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def sec_upload_id_files_tus_fid_patch(
        self, id: str, fid: str, *, upload_offset: int, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Endpoint for receiving the binary data belonging to a file.
        The file must have been created before using a POST request to
        the parent path url.

        The `Upload-Offset` header must be specified, it may be set to
        `0`.

        You may also use the `POST` method instead.

        Please see the
        [protocol](https://tus.io/protocols/resumable-upload.html)
        specification for more details.

        Parameters
        ----------
        id : str
            A share identifier

        fid : str
            A file identifier

        upload_offset : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"sec/upload/{encode_path_param(id)}/files/tus/{encode_path_param(fid)}",
            method="PATCH",
            headers={
                "Upload-Offset": str(upload_offset) if upload_offset is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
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
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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

    async def sec_upload_id_files_tus_fid_head(
        self, id: str, fid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Returns the upload status of the file. Returns the total
        expected length and the number of bytes that have really been
        saved. This is used by clients to determine the next
        `Upload-Offset` to use.

        Please see the
        [protocol](https://tus.io/protocols/resumable-upload.html)
        specification for more details.

        Parameters
        ----------
        id : str
            A share identifier

        fid : str
            A file identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"sec/upload/{encode_path_param(id)}/files/tus/{encode_path_param(fid)}",
            method="HEAD",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 422:
                raise UnprocessableEntityError(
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
