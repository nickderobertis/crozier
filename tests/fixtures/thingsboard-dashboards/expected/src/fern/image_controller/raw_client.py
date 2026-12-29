

import contextlib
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
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.json_node import JsonNode
from ..types.page_data_tb_resource_info import PageDataTbResourceInfo
from ..types.resource_export_data import ResourceExportData
from ..types.resource_export_data_sub_type import ResourceExportDataSubType
from ..types.resource_export_data_type import ResourceExportDataType
from ..types.tb_image_delete_result import TbImageDeleteResult
from ..types.tb_resource_id import TbResourceId
from ..types.tb_resource_info import TbResourceInfo
from ..types.tb_resource_info_resource_sub_type import TbResourceInfoResourceSubType
from ..types.tb_resource_info_resource_type import TbResourceInfoResourceType
from ..types.tenant_id import TenantId
from .types.delete_image_request_type import DeleteImageRequestType
from .types.download_image_preview_request_type import DownloadImagePreviewRequestType
from .types.download_image_request_type import DownloadImageRequestType
from .types.export_image_request_type import ExportImageRequestType
from .types.get_image_info_request_type import GetImageInfoRequestType
from .types.get_images_request_image_sub_type import GetImagesRequestImageSubType
from .types.get_images_request_sort_order import GetImagesRequestSortOrder
from .types.get_images_request_sort_property import GetImagesRequestSortProperty
from .types.update_image_info_request_type import UpdateImageInfoRequestType
from .types.update_image_public_status_request_type import UpdateImagePublicStatusRequestType
from .types.update_image_request_type import UpdateImageRequestType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawImageControllerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    @contextlib.contextmanager
    def download_image(
        self,
        type: DownloadImageRequestType,
        key: str,
        *,
        if_none_match: typing.Optional[str] = None,
        accept_encoding: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Parameters
        ----------
        type : DownloadImageRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        if_none_match : typing.Optional[str]

        accept_encoding : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            OK
        """
        with self._client_wrapper.httpx_client.stream(
            f"api/images/{encode_path_param(type)}/{encode_path_param(key)}",
            method="GET",
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
                "Accept-Encoding": str(accept_encoding) if accept_encoding is not None else None,
            },
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()

    def update_image(
        self,
        type: UpdateImageRequestType,
        key: str,
        *,
        file: core.File,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TbResourceInfo]:
        """
        Parameters
        ----------
        type : UpdateImageRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TbResourceInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/images/{encode_path_param(type)}/{encode_path_param(key)}",
            method="PUT",
            data={},
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TbResourceInfo,
                    parse_obj_as(
                        type_=TbResourceInfo,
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

    def delete_image(
        self,
        type: DeleteImageRequestType,
        key: str,
        *,
        force: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TbImageDeleteResult]:
        """
        Parameters
        ----------
        type : DeleteImageRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        force : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TbImageDeleteResult]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/images/{encode_path_param(type)}/{encode_path_param(key)}",
            method="DELETE",
            params={
                "force": force,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TbImageDeleteResult,
                    parse_obj_as(
                        type_=TbImageDeleteResult,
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

    def update_image_public_status(
        self,
        type: UpdateImagePublicStatusRequestType,
        key: str,
        is_public: bool,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TbResourceInfo]:
        """
        Parameters
        ----------
        type : UpdateImagePublicStatusRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        is_public : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TbResourceInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/images/{encode_path_param(type)}/{encode_path_param(key)}/public/{encode_path_param(is_public)}",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TbResourceInfo,
                    parse_obj_as(
                        type_=TbResourceInfo,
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

    def get_image_info(
        self, type: GetImageInfoRequestType, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TbResourceInfo]:
        """
        Parameters
        ----------
        type : GetImageInfoRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TbResourceInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/images/{encode_path_param(type)}/{encode_path_param(key)}/info",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TbResourceInfo,
                    parse_obj_as(
                        type_=TbResourceInfo,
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

    def update_image_info(
        self,
        type: UpdateImageInfoRequestType,
        key: str,
        *,
        id: typing.Optional[TbResourceId] = OMIT,
        created_time: typing.Optional[int] = OMIT,
        tenant_id: typing.Optional[TenantId] = OMIT,
        title: typing.Optional[str] = OMIT,
        resource_type: typing.Optional[TbResourceInfoResourceType] = OMIT,
        resource_sub_type: typing.Optional[TbResourceInfoResourceSubType] = OMIT,
        resource_key: typing.Optional[str] = OMIT,
        public_resource_key: typing.Optional[str] = OMIT,
        etag: typing.Optional[str] = OMIT,
        file_name: typing.Optional[str] = OMIT,
        descriptor: typing.Optional[JsonNode] = OMIT,
        name: typing.Optional[str] = OMIT,
        public: typing.Optional[bool] = OMIT,
        link: typing.Optional[str] = OMIT,
        public_link: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TbResourceInfo]:
        """
        Parameters
        ----------
        type : UpdateImageInfoRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        id : typing.Optional[TbResourceId]
            JSON object with the Resource Id. Specify this field to update the Resource. Referencing non-existing Resource Id will cause error. Omit this field to create new Resource.

        created_time : typing.Optional[int]
            Timestamp of the resource creation, in milliseconds

        tenant_id : typing.Optional[TenantId]
            JSON object with Tenant Id. Tenant Id of the resource can't be changed.

        title : typing.Optional[str]
            Resource title.

        resource_type : typing.Optional[TbResourceInfoResourceType]
            Resource type.

        resource_sub_type : typing.Optional[TbResourceInfoResourceSubType]
            Resource sub type.

        resource_key : typing.Optional[str]
            Resource key.

        public_resource_key : typing.Optional[str]

        etag : typing.Optional[str]
            Resource etag.

        file_name : typing.Optional[str]
            Resource file name.

        descriptor : typing.Optional[JsonNode]

        name : typing.Optional[str]

        public : typing.Optional[bool]

        link : typing.Optional[str]

        public_link : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TbResourceInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/images/{encode_path_param(type)}/{encode_path_param(key)}/info",
            method="PUT",
            json={
                "id": convert_and_respect_annotation_metadata(object_=id, annotation=TbResourceId, direction="write"),
                "createdTime": created_time,
                "tenantId": convert_and_respect_annotation_metadata(
                    object_=tenant_id, annotation=TenantId, direction="write"
                ),
                "title": title,
                "resourceType": resource_type,
                "resourceSubType": resource_sub_type,
                "resourceKey": resource_key,
                "publicResourceKey": public_resource_key,
                "etag": etag,
                "fileName": file_name,
                "descriptor": descriptor,
                "name": name,
                "public": public,
                "link": link,
                "publicLink": public_link,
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
                    TbResourceInfo,
                    parse_obj_as(
                        type_=TbResourceInfo,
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

    def import_image(
        self,
        *,
        link: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        type: typing.Optional[ResourceExportDataType] = OMIT,
        sub_type: typing.Optional[ResourceExportDataSubType] = OMIT,
        resource_key: typing.Optional[str] = OMIT,
        file_name: typing.Optional[str] = OMIT,
        public_resource_key: typing.Optional[str] = OMIT,
        is_public: typing.Optional[bool] = OMIT,
        media_type: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        public: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TbResourceInfo]:
        """
        Parameters
        ----------
        link : typing.Optional[str]

        title : typing.Optional[str]

        type : typing.Optional[ResourceExportDataType]

        sub_type : typing.Optional[ResourceExportDataSubType]

        resource_key : typing.Optional[str]

        file_name : typing.Optional[str]

        public_resource_key : typing.Optional[str]

        is_public : typing.Optional[bool]

        media_type : typing.Optional[str]

        data : typing.Optional[str]

        public : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TbResourceInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/image/import",
            method="PUT",
            json={
                "link": link,
                "title": title,
                "type": type,
                "subType": sub_type,
                "resourceKey": resource_key,
                "fileName": file_name,
                "publicResourceKey": public_resource_key,
                "isPublic": is_public,
                "mediaType": media_type,
                "data": data,
                "public": public,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TbResourceInfo,
                    parse_obj_as(
                        type_=TbResourceInfo,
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

    def upload_image(
        self,
        *,
        file: core.File,
        title: typing.Optional[str] = OMIT,
        image_sub_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TbResourceInfo]:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        title : typing.Optional[str]

        image_sub_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TbResourceInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/image",
            method="POST",
            data={
                "title": title,
                "imageSubType": image_sub_type,
            },
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TbResourceInfo,
                    parse_obj_as(
                        type_=TbResourceInfo,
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

    def get_images(
        self,
        *,
        page_size: int,
        page: int,
        image_sub_type: typing.Optional[GetImagesRequestImageSubType] = None,
        include_system_images: typing.Optional[bool] = None,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetImagesRequestSortProperty] = None,
        sort_order: typing.Optional[GetImagesRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PageDataTbResourceInfo]:
        """
        Parameters
        ----------
        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        image_sub_type : typing.Optional[GetImagesRequestImageSubType]
            A string value representing resource sub-type.

        include_system_images : typing.Optional[bool]
            Use 'true' to include system images. Disabled by default. Ignored for requests by users with system administrator authority.

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the resource title.

        sort_property : typing.Optional[GetImagesRequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetImagesRequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PageDataTbResourceInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/images",
            method="GET",
            params={
                "pageSize": page_size,
                "page": page,
                "imageSubType": image_sub_type,
                "includeSystemImages": include_system_images,
                "textSearch": text_search,
                "sortProperty": sort_property,
                "sortOrder": sort_order,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PageDataTbResourceInfo,
                    parse_obj_as(
                        type_=PageDataTbResourceInfo,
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

    @contextlib.contextmanager
    def download_image_preview(
        self,
        type: DownloadImagePreviewRequestType,
        key: str,
        *,
        if_none_match: typing.Optional[str] = None,
        accept_encoding: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Parameters
        ----------
        type : DownloadImagePreviewRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        if_none_match : typing.Optional[str]

        accept_encoding : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            OK
        """
        with self._client_wrapper.httpx_client.stream(
            f"api/images/{encode_path_param(type)}/{encode_path_param(key)}/preview",
            method="GET",
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
                "Accept-Encoding": str(accept_encoding) if accept_encoding is not None else None,
            },
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()

    def export_image(
        self, type: ExportImageRequestType, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ResourceExportData]:
        """
        Parameters
        ----------
        type : ExportImageRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ResourceExportData]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/images/{encode_path_param(type)}/{encode_path_param(key)}/export",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResourceExportData,
                    parse_obj_as(
                        type_=ResourceExportData,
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

    @contextlib.contextmanager
    def download_public_image(
        self,
        public_resource_key: str,
        *,
        if_none_match: typing.Optional[str] = None,
        accept_encoding: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Parameters
        ----------
        public_resource_key : str

        if_none_match : typing.Optional[str]

        accept_encoding : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            OK
        """
        with self._client_wrapper.httpx_client.stream(
            f"api/images/public/{encode_path_param(public_resource_key)}",
            method="GET",
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
                "Accept-Encoding": str(accept_encoding) if accept_encoding is not None else None,
            },
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()


class AsyncRawImageControllerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    @contextlib.asynccontextmanager
    async def download_image(
        self,
        type: DownloadImageRequestType,
        key: str,
        *,
        if_none_match: typing.Optional[str] = None,
        accept_encoding: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Parameters
        ----------
        type : DownloadImageRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        if_none_match : typing.Optional[str]

        accept_encoding : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            OK
        """
        async with self._client_wrapper.httpx_client.stream(
            f"api/images/{encode_path_param(type)}/{encode_path_param(key)}",
            method="GET",
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
                "Accept-Encoding": str(accept_encoding) if accept_encoding is not None else None,
            },
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return AsyncHttpResponse(
                            response=_response,
                            data=(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size)),
                        )
                    await _response.aread()
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()

    async def update_image(
        self,
        type: UpdateImageRequestType,
        key: str,
        *,
        file: core.File,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TbResourceInfo]:
        """
        Parameters
        ----------
        type : UpdateImageRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TbResourceInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/images/{encode_path_param(type)}/{encode_path_param(key)}",
            method="PUT",
            data={},
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TbResourceInfo,
                    parse_obj_as(
                        type_=TbResourceInfo,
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

    async def delete_image(
        self,
        type: DeleteImageRequestType,
        key: str,
        *,
        force: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TbImageDeleteResult]:
        """
        Parameters
        ----------
        type : DeleteImageRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        force : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TbImageDeleteResult]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/images/{encode_path_param(type)}/{encode_path_param(key)}",
            method="DELETE",
            params={
                "force": force,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TbImageDeleteResult,
                    parse_obj_as(
                        type_=TbImageDeleteResult,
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

    async def update_image_public_status(
        self,
        type: UpdateImagePublicStatusRequestType,
        key: str,
        is_public: bool,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TbResourceInfo]:
        """
        Parameters
        ----------
        type : UpdateImagePublicStatusRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        is_public : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TbResourceInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/images/{encode_path_param(type)}/{encode_path_param(key)}/public/{encode_path_param(is_public)}",
            method="PUT",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TbResourceInfo,
                    parse_obj_as(
                        type_=TbResourceInfo,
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

    async def get_image_info(
        self, type: GetImageInfoRequestType, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TbResourceInfo]:
        """
        Parameters
        ----------
        type : GetImageInfoRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TbResourceInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/images/{encode_path_param(type)}/{encode_path_param(key)}/info",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TbResourceInfo,
                    parse_obj_as(
                        type_=TbResourceInfo,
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

    async def update_image_info(
        self,
        type: UpdateImageInfoRequestType,
        key: str,
        *,
        id: typing.Optional[TbResourceId] = OMIT,
        created_time: typing.Optional[int] = OMIT,
        tenant_id: typing.Optional[TenantId] = OMIT,
        title: typing.Optional[str] = OMIT,
        resource_type: typing.Optional[TbResourceInfoResourceType] = OMIT,
        resource_sub_type: typing.Optional[TbResourceInfoResourceSubType] = OMIT,
        resource_key: typing.Optional[str] = OMIT,
        public_resource_key: typing.Optional[str] = OMIT,
        etag: typing.Optional[str] = OMIT,
        file_name: typing.Optional[str] = OMIT,
        descriptor: typing.Optional[JsonNode] = OMIT,
        name: typing.Optional[str] = OMIT,
        public: typing.Optional[bool] = OMIT,
        link: typing.Optional[str] = OMIT,
        public_link: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TbResourceInfo]:
        """
        Parameters
        ----------
        type : UpdateImageInfoRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        id : typing.Optional[TbResourceId]
            JSON object with the Resource Id. Specify this field to update the Resource. Referencing non-existing Resource Id will cause error. Omit this field to create new Resource.

        created_time : typing.Optional[int]
            Timestamp of the resource creation, in milliseconds

        tenant_id : typing.Optional[TenantId]
            JSON object with Tenant Id. Tenant Id of the resource can't be changed.

        title : typing.Optional[str]
            Resource title.

        resource_type : typing.Optional[TbResourceInfoResourceType]
            Resource type.

        resource_sub_type : typing.Optional[TbResourceInfoResourceSubType]
            Resource sub type.

        resource_key : typing.Optional[str]
            Resource key.

        public_resource_key : typing.Optional[str]

        etag : typing.Optional[str]
            Resource etag.

        file_name : typing.Optional[str]
            Resource file name.

        descriptor : typing.Optional[JsonNode]

        name : typing.Optional[str]

        public : typing.Optional[bool]

        link : typing.Optional[str]

        public_link : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TbResourceInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/images/{encode_path_param(type)}/{encode_path_param(key)}/info",
            method="PUT",
            json={
                "id": convert_and_respect_annotation_metadata(object_=id, annotation=TbResourceId, direction="write"),
                "createdTime": created_time,
                "tenantId": convert_and_respect_annotation_metadata(
                    object_=tenant_id, annotation=TenantId, direction="write"
                ),
                "title": title,
                "resourceType": resource_type,
                "resourceSubType": resource_sub_type,
                "resourceKey": resource_key,
                "publicResourceKey": public_resource_key,
                "etag": etag,
                "fileName": file_name,
                "descriptor": descriptor,
                "name": name,
                "public": public,
                "link": link,
                "publicLink": public_link,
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
                    TbResourceInfo,
                    parse_obj_as(
                        type_=TbResourceInfo,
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

    async def import_image(
        self,
        *,
        link: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        type: typing.Optional[ResourceExportDataType] = OMIT,
        sub_type: typing.Optional[ResourceExportDataSubType] = OMIT,
        resource_key: typing.Optional[str] = OMIT,
        file_name: typing.Optional[str] = OMIT,
        public_resource_key: typing.Optional[str] = OMIT,
        is_public: typing.Optional[bool] = OMIT,
        media_type: typing.Optional[str] = OMIT,
        data: typing.Optional[str] = OMIT,
        public: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TbResourceInfo]:
        """
        Parameters
        ----------
        link : typing.Optional[str]

        title : typing.Optional[str]

        type : typing.Optional[ResourceExportDataType]

        sub_type : typing.Optional[ResourceExportDataSubType]

        resource_key : typing.Optional[str]

        file_name : typing.Optional[str]

        public_resource_key : typing.Optional[str]

        is_public : typing.Optional[bool]

        media_type : typing.Optional[str]

        data : typing.Optional[str]

        public : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TbResourceInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/image/import",
            method="PUT",
            json={
                "link": link,
                "title": title,
                "type": type,
                "subType": sub_type,
                "resourceKey": resource_key,
                "fileName": file_name,
                "publicResourceKey": public_resource_key,
                "isPublic": is_public,
                "mediaType": media_type,
                "data": data,
                "public": public,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TbResourceInfo,
                    parse_obj_as(
                        type_=TbResourceInfo,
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

    async def upload_image(
        self,
        *,
        file: core.File,
        title: typing.Optional[str] = OMIT,
        image_sub_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TbResourceInfo]:
        """
        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        title : typing.Optional[str]

        image_sub_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TbResourceInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/image",
            method="POST",
            data={
                "title": title,
                "imageSubType": image_sub_type,
            },
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TbResourceInfo,
                    parse_obj_as(
                        type_=TbResourceInfo,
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

    async def get_images(
        self,
        *,
        page_size: int,
        page: int,
        image_sub_type: typing.Optional[GetImagesRequestImageSubType] = None,
        include_system_images: typing.Optional[bool] = None,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetImagesRequestSortProperty] = None,
        sort_order: typing.Optional[GetImagesRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PageDataTbResourceInfo]:
        """
        Parameters
        ----------
        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        image_sub_type : typing.Optional[GetImagesRequestImageSubType]
            A string value representing resource sub-type.

        include_system_images : typing.Optional[bool]
            Use 'true' to include system images. Disabled by default. Ignored for requests by users with system administrator authority.

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the resource title.

        sort_property : typing.Optional[GetImagesRequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetImagesRequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PageDataTbResourceInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/images",
            method="GET",
            params={
                "pageSize": page_size,
                "page": page,
                "imageSubType": image_sub_type,
                "includeSystemImages": include_system_images,
                "textSearch": text_search,
                "sortProperty": sort_property,
                "sortOrder": sort_order,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PageDataTbResourceInfo,
                    parse_obj_as(
                        type_=PageDataTbResourceInfo,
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

    @contextlib.asynccontextmanager
    async def download_image_preview(
        self,
        type: DownloadImagePreviewRequestType,
        key: str,
        *,
        if_none_match: typing.Optional[str] = None,
        accept_encoding: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Parameters
        ----------
        type : DownloadImagePreviewRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        if_none_match : typing.Optional[str]

        accept_encoding : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            OK
        """
        async with self._client_wrapper.httpx_client.stream(
            f"api/images/{encode_path_param(type)}/{encode_path_param(key)}/preview",
            method="GET",
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
                "Accept-Encoding": str(accept_encoding) if accept_encoding is not None else None,
            },
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return AsyncHttpResponse(
                            response=_response,
                            data=(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size)),
                        )
                    await _response.aread()
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()

    async def export_image(
        self, type: ExportImageRequestType, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ResourceExportData]:
        """
        Parameters
        ----------
        type : ExportImageRequestType
            Type of the image: tenant or system

        key : str
            Image resource key, for example thermostats_dashboard_background.jpeg

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ResourceExportData]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/images/{encode_path_param(type)}/{encode_path_param(key)}/export",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ResourceExportData,
                    parse_obj_as(
                        type_=ResourceExportData,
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

    @contextlib.asynccontextmanager
    async def download_public_image(
        self,
        public_resource_key: str,
        *,
        if_none_match: typing.Optional[str] = None,
        accept_encoding: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Parameters
        ----------
        public_resource_key : str

        if_none_match : typing.Optional[str]

        accept_encoding : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            OK
        """
        async with self._client_wrapper.httpx_client.stream(
            f"api/images/public/{encode_path_param(public_resource_key)}",
            method="GET",
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
                "Accept-Encoding": str(accept_encoding) if accept_encoding is not None else None,
            },
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return AsyncHttpResponse(
                            response=_response,
                            data=(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size)),
                        )
                    await _response.aread()
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()
