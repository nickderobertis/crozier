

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
from ..types.lw_m2m_object import LwM2MObject
from ..types.page_data_tb_resource_info import PageDataTbResourceInfo
from ..types.tb_resource import TbResource
from ..types.tb_resource_delete_result import TbResourceDeleteResult
from ..types.tb_resource_id import TbResourceId
from ..types.tb_resource_info import TbResourceInfo
from ..types.tb_resource_info_resource_sub_type import TbResourceInfoResourceSubType
from ..types.tb_resource_info_resource_type import TbResourceInfoResourceType
from ..types.tb_resource_resource_sub_type import TbResourceResourceSubType
from ..types.tb_resource_resource_type import TbResourceResourceType
from ..types.tenant_id import TenantId
from .types.download_resource_if_changed_request_resource_type import DownloadResourceIfChangedRequestResourceType
from .types.download_resource_if_changed_request_scope import DownloadResourceIfChangedRequestScope
from .types.get_lwm2m_list_objects_page_request_sort_order import GetLwm2MListObjectsPageRequestSortOrder
from .types.get_lwm2m_list_objects_page_request_sort_property import GetLwm2MListObjectsPageRequestSortProperty
from .types.get_lwm2m_list_objects_request_sort_order import GetLwm2MListObjectsRequestSortOrder
from .types.get_lwm2m_list_objects_request_sort_property import GetLwm2MListObjectsRequestSortProperty
from .types.get_resource_info_request_resource_type import GetResourceInfoRequestResourceType
from .types.get_resource_info_request_scope import GetResourceInfoRequestScope
from .types.get_resources_request_resource_sub_type import GetResourcesRequestResourceSubType
from .types.get_resources_request_resource_type import GetResourcesRequestResourceType
from .types.get_resources_request_sort_order import GetResourcesRequestSortOrder
from .types.get_resources_request_sort_property import GetResourcesRequestSortProperty
from .types.get_resources_response import GetResourcesResponse
from .types.get_tenant_resources_request_sort_order import GetTenantResourcesRequestSortOrder
from .types.get_tenant_resources_request_sort_property import GetTenantResourcesRequestSortProperty
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawTbResourceControllerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def update_resource_info(
        self,
        id_: str,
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
        id_ : str
            Unique identifier of the Resource to update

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
            f"api/resource/{encode_path_param(id_)}/info",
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

    def update_resource_data(
        self, id: str, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TbResourceInfo]:
        """
        Parameters
        ----------
        id : str
            Unique identifier of the Resource to update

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
            f"api/resource/{encode_path_param(id)}/data",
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

    def get_resources(
        self,
        *,
        page_size: int,
        page: int,
        resource_type: typing.Optional[GetResourcesRequestResourceType] = None,
        resource_sub_type: typing.Optional[GetResourcesRequestResourceSubType] = None,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetResourcesRequestSortProperty] = None,
        sort_order: typing.Optional[GetResourcesRequestSortOrder] = None,
        resource_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetResourcesResponse]:
        """
        Returns a page of Resource Info objects owned by tenant or sysadmin. You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details. Resource Info is a lightweight object that includes main information about the Resource excluding the heavyweight data.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        resource_type : typing.Optional[GetResourcesRequestResourceType]
            A string value representing the resource type.

        resource_sub_type : typing.Optional[GetResourcesRequestResourceSubType]
            A string value representing the resource sub-type.

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the resource title.

        sort_property : typing.Optional[GetResourcesRequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetResourcesRequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        resource_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of resource ids, separated by comma ','

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetResourcesResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/resource",
            method="GET",
            params={
                "pageSize": page_size,
                "page": page,
                "resourceType": resource_type,
                "resourceSubType": resource_sub_type,
                "textSearch": text_search,
                "sortProperty": sort_property,
                "sortOrder": sort_order,
                "resourceIds": resource_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetResourcesResponse,
                    parse_obj_as(
                        type_=GetResourcesResponse,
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

    def save_resource(
        self,
        *,
        id: typing.Optional[TbResourceId] = OMIT,
        created_time: typing.Optional[int] = OMIT,
        tenant_id: typing.Optional[TenantId] = OMIT,
        title: typing.Optional[str] = OMIT,
        resource_type: typing.Optional[TbResourceResourceType] = OMIT,
        resource_sub_type: typing.Optional[TbResourceResourceSubType] = OMIT,
        resource_key: typing.Optional[str] = OMIT,
        public_resource_key: typing.Optional[str] = OMIT,
        etag: typing.Optional[str] = OMIT,
        file_name: typing.Optional[str] = OMIT,
        descriptor: typing.Optional[JsonNode] = OMIT,
        data: typing.Optional[str] = OMIT,
        preview: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        public: typing.Optional[bool] = OMIT,
        link: typing.Optional[str] = OMIT,
        public_link: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TbResourceInfo]:
        """
        Create or update the Resource. When creating the Resource, platform generates Resource id as [time-based UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier#Version_1_(date-time_and_MAC_address)). The newly created Resource id will be present in the response. Specify existing Resource id to update the Resource. Referencing non-existing Resource Id will cause 'Not Found' error.

        Resource combination of the title with the key is unique in the scope of tenant. Remove 'id', 'tenantId' from the request body example (below) to create new Resource entity.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        id : typing.Optional[TbResourceId]
            JSON object with the Resource Id. Specify this field to update the Resource. Referencing non-existing Resource Id will cause error. Omit this field to create new Resource.

        created_time : typing.Optional[int]
            Timestamp of the resource creation, in milliseconds

        tenant_id : typing.Optional[TenantId]
            JSON object with Tenant Id. Tenant Id of the resource can't be changed.

        title : typing.Optional[str]
            Resource title.

        resource_type : typing.Optional[TbResourceResourceType]
            Resource type.

        resource_sub_type : typing.Optional[TbResourceResourceSubType]
            Resource sub type.

        resource_key : typing.Optional[str]
            Resource key.

        public_resource_key : typing.Optional[str]

        etag : typing.Optional[str]
            Resource etag.

        file_name : typing.Optional[str]
            Resource file name.

        descriptor : typing.Optional[JsonNode]

        data : typing.Optional[str]
            Resource data.

        preview : typing.Optional[str]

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
            "api/resource",
            method="POST",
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
                "data": data,
                "preview": preview,
                "name": name,
                "public": public,
                "link": link,
                "publicLink": public_link,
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

    def upload_resource(
        self,
        *,
        resource_type: str,
        file: core.File,
        title: typing.Optional[str] = OMIT,
        descriptor: typing.Optional[str] = OMIT,
        resource_sub_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TbResourceInfo]:
        """
        Create the Resource using multipart file upload.

        Resource combination of the title with the key is unique in the scope of tenant.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        resource_type : str
            Resource type.

        file : core.File
            See core.File for more documentation

        title : typing.Optional[str]
            Resource title.

        descriptor : typing.Optional[str]
            Resource descriptor (JSON).

        resource_sub_type : typing.Optional[str]
            Resource sub type.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TbResourceInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/resource/upload",
            method="POST",
            data={
                "title": title,
                "resourceType": resource_type,
                "descriptor": descriptor,
                "resourceSubType": resource_sub_type,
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

    @contextlib.contextmanager
    def download_resource_if_changed(
        self,
        resource_type: DownloadResourceIfChangedRequestResourceType,
        scope: DownloadResourceIfChangedRequestScope,
        key: str,
        *,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Download resource with a given type and key for the given scope

        Available for any authorized user.

        Parameters
        ----------
        resource_type : DownloadResourceIfChangedRequestResourceType
            Type of the resource

        scope : DownloadResourceIfChangedRequestScope
            Scope of the resource

        key : str
            Key of the resource, e.g. 'extension.js'

        if_none_match : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            OK
        """
        with self._client_wrapper.httpx_client.stream(
            f"api/resource/{encode_path_param(resource_type)}/{encode_path_param(scope)}/{encode_path_param(key)}",
            method="GET",
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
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

    def get_resource_info(
        self,
        resource_type: GetResourceInfoRequestResourceType,
        scope: GetResourceInfoRequestScope,
        key: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TbResourceInfo]:
        """
        Get info for the resource with the given type, scope and key. Resource Info is a lightweight object that includes main information about the Resource excluding the heavyweight data.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        resource_type : GetResourceInfoRequestResourceType
            Type of the resource

        scope : GetResourceInfoRequestScope
            Scope of the resource

        key : str
            Key of the resource, e.g. 'extension.js'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TbResourceInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/resource/{encode_path_param(resource_type)}/{encode_path_param(scope)}/{encode_path_param(key)}/info",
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

    def get_resource_by_id(
        self, resource_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TbResource]:
        """
        Fetch the Resource object based on the provided Resource Id. Resource is a heavyweight object that includes main information about the Resource and also data.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        resource_id : str
            A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TbResource]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/resource/{encode_path_param(resource_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TbResource,
                    parse_obj_as(
                        type_=TbResource,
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

    def delete_resource(
        self,
        resource_id: str,
        *,
        force: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[TbResourceDeleteResult]:
        """
        Deletes the Resource. Referencing non-existing Resource Id will cause an error.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        resource_id : str
            A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        force : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TbResourceDeleteResult]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/resource/{encode_path_param(resource_id)}",
            method="DELETE",
            params={
                "force": force,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TbResourceDeleteResult,
                    parse_obj_as(
                        type_=TbResourceDeleteResult,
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
    def download_resource(
        self, resource_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Download Resource based on the provided Resource Id.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        resource_id : str
            A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            OK
        """
        with self._client_wrapper.httpx_client.stream(
            f"api/resource/{encode_path_param(resource_id)}/download",
            method="GET",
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

    def get_tenant_resources(
        self,
        *,
        page_size: int,
        page: int,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetTenantResourcesRequestSortProperty] = None,
        sort_order: typing.Optional[GetTenantResourcesRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PageDataTbResourceInfo]:
        """
        Returns a page of Resource Info objects owned by tenant. You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details. Resource Info is a lightweight object that includes main information about the Resource excluding the heavyweight data.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the resource title.

        sort_property : typing.Optional[GetTenantResourcesRequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetTenantResourcesRequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PageDataTbResourceInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/resource/tenant",
            method="GET",
            params={
                "pageSize": page_size,
                "page": page,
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
    def download_pkcs12resource_if_changed(
        self,
        resource_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Download Resource based on the provided Resource Id or return 304 status code if resource was not changed.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        resource_id : str
            A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        if_none_match : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            OK
        """
        with self._client_wrapper.httpx_client.stream(
            f"api/resource/pkcs12/{encode_path_param(resource_id)}/download",
            method="GET",
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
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

    def get_lwm2m_list_objects(
        self,
        *,
        sort_order: GetLwm2MListObjectsRequestSortOrder,
        sort_property: GetLwm2MListObjectsRequestSortProperty,
        object_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[LwM2MObject]]:
        """
        Returns a page of LwM2M objects parsed from Resources with type 'LWM2M_MODEL' owned by tenant or sysadmin. You can specify parameters to filter the results. LwM2M Object is a object that includes information about the LwM2M model which can be used in transport configuration for the LwM2M device profile.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        sort_order : GetLwm2MListObjectsRequestSortOrder
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        sort_property : GetLwm2MListObjectsRequestSortProperty
            Property of entity to sort by

        object_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            LwM2M Object ids.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LwM2MObject]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/resource/lwm2m",
            method="GET",
            params={
                "sortOrder": sort_order,
                "sortProperty": sort_property,
                "objectIds": object_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LwM2MObject],
                    parse_obj_as(
                        type_=typing.List[LwM2MObject],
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
    def download_lwm2m_resource_if_changed(
        self,
        resource_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Download Resource based on the provided Resource Id or return 304 status code if resource was not changed.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        resource_id : str
            A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        if_none_match : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            OK
        """
        with self._client_wrapper.httpx_client.stream(
            f"api/resource/lwm2m/{encode_path_param(resource_id)}/download",
            method="GET",
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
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

    def get_lwm2m_list_objects_page(
        self,
        *,
        page_size: int,
        page: int,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetLwm2MListObjectsPageRequestSortProperty] = None,
        sort_order: typing.Optional[GetLwm2MListObjectsPageRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[LwM2MObject]]:
        """
        Returns a page of LwM2M objects parsed from Resources with type 'LWM2M_MODEL' owned by tenant or sysadmin. You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details. LwM2M Object is a object that includes information about the LwM2M model which can be used in transport configuration for the LwM2M device profile.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the resource title.

        sort_property : typing.Optional[GetLwm2MListObjectsPageRequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetLwm2MListObjectsPageRequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LwM2MObject]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/resource/lwm2m/page",
            method="GET",
            params={
                "pageSize": page_size,
                "page": page,
                "textSearch": text_search,
                "sortProperty": sort_property,
                "sortOrder": sort_order,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LwM2MObject],
                    parse_obj_as(
                        type_=typing.List[LwM2MObject],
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
    def download_js_resource_if_changed(
        self,
        resource_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Download Resource based on the provided Resource Id or return 304 status code if resource was not changed.

        Available for any authorized user.

        Parameters
        ----------
        resource_id : str
            A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        if_none_match : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            OK
        """
        with self._client_wrapper.httpx_client.stream(
            f"api/resource/js/{encode_path_param(resource_id)}/download",
            method="GET",
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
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

    @contextlib.contextmanager
    def download_jks_resource_if_changed(
        self,
        resource_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Download Resource based on the provided Resource Id or return 304 status code if resource was not changed.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        resource_id : str
            A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        if_none_match : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]
            OK
        """
        with self._client_wrapper.httpx_client.stream(
            f"api/resource/jks/{encode_path_param(resource_id)}/download",
            method="GET",
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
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

    def get_resource_info_by_id(
        self, resource_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TbResourceInfo]:
        """
        Fetch the Resource Info object based on the provided Resource Id. Resource Info is a lightweight object that includes main information about the Resource excluding the heavyweight data.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        resource_id : str
            A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TbResourceInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/resource/info/{encode_path_param(resource_id)}",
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


class AsyncRawTbResourceControllerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def update_resource_info(
        self,
        id_: str,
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
        id_ : str
            Unique identifier of the Resource to update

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
            f"api/resource/{encode_path_param(id_)}/info",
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

    async def update_resource_data(
        self, id: str, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TbResourceInfo]:
        """
        Parameters
        ----------
        id : str
            Unique identifier of the Resource to update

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
            f"api/resource/{encode_path_param(id)}/data",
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

    async def get_resources(
        self,
        *,
        page_size: int,
        page: int,
        resource_type: typing.Optional[GetResourcesRequestResourceType] = None,
        resource_sub_type: typing.Optional[GetResourcesRequestResourceSubType] = None,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetResourcesRequestSortProperty] = None,
        sort_order: typing.Optional[GetResourcesRequestSortOrder] = None,
        resource_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetResourcesResponse]:
        """
        Returns a page of Resource Info objects owned by tenant or sysadmin. You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details. Resource Info is a lightweight object that includes main information about the Resource excluding the heavyweight data.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        resource_type : typing.Optional[GetResourcesRequestResourceType]
            A string value representing the resource type.

        resource_sub_type : typing.Optional[GetResourcesRequestResourceSubType]
            A string value representing the resource sub-type.

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the resource title.

        sort_property : typing.Optional[GetResourcesRequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetResourcesRequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        resource_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of resource ids, separated by comma ','

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetResourcesResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/resource",
            method="GET",
            params={
                "pageSize": page_size,
                "page": page,
                "resourceType": resource_type,
                "resourceSubType": resource_sub_type,
                "textSearch": text_search,
                "sortProperty": sort_property,
                "sortOrder": sort_order,
                "resourceIds": resource_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetResourcesResponse,
                    parse_obj_as(
                        type_=GetResourcesResponse,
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

    async def save_resource(
        self,
        *,
        id: typing.Optional[TbResourceId] = OMIT,
        created_time: typing.Optional[int] = OMIT,
        tenant_id: typing.Optional[TenantId] = OMIT,
        title: typing.Optional[str] = OMIT,
        resource_type: typing.Optional[TbResourceResourceType] = OMIT,
        resource_sub_type: typing.Optional[TbResourceResourceSubType] = OMIT,
        resource_key: typing.Optional[str] = OMIT,
        public_resource_key: typing.Optional[str] = OMIT,
        etag: typing.Optional[str] = OMIT,
        file_name: typing.Optional[str] = OMIT,
        descriptor: typing.Optional[JsonNode] = OMIT,
        data: typing.Optional[str] = OMIT,
        preview: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        public: typing.Optional[bool] = OMIT,
        link: typing.Optional[str] = OMIT,
        public_link: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TbResourceInfo]:
        """
        Create or update the Resource. When creating the Resource, platform generates Resource id as [time-based UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier#Version_1_(date-time_and_MAC_address)). The newly created Resource id will be present in the response. Specify existing Resource id to update the Resource. Referencing non-existing Resource Id will cause 'Not Found' error.

        Resource combination of the title with the key is unique in the scope of tenant. Remove 'id', 'tenantId' from the request body example (below) to create new Resource entity.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        id : typing.Optional[TbResourceId]
            JSON object with the Resource Id. Specify this field to update the Resource. Referencing non-existing Resource Id will cause error. Omit this field to create new Resource.

        created_time : typing.Optional[int]
            Timestamp of the resource creation, in milliseconds

        tenant_id : typing.Optional[TenantId]
            JSON object with Tenant Id. Tenant Id of the resource can't be changed.

        title : typing.Optional[str]
            Resource title.

        resource_type : typing.Optional[TbResourceResourceType]
            Resource type.

        resource_sub_type : typing.Optional[TbResourceResourceSubType]
            Resource sub type.

        resource_key : typing.Optional[str]
            Resource key.

        public_resource_key : typing.Optional[str]

        etag : typing.Optional[str]
            Resource etag.

        file_name : typing.Optional[str]
            Resource file name.

        descriptor : typing.Optional[JsonNode]

        data : typing.Optional[str]
            Resource data.

        preview : typing.Optional[str]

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
            "api/resource",
            method="POST",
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
                "data": data,
                "preview": preview,
                "name": name,
                "public": public,
                "link": link,
                "publicLink": public_link,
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

    async def upload_resource(
        self,
        *,
        resource_type: str,
        file: core.File,
        title: typing.Optional[str] = OMIT,
        descriptor: typing.Optional[str] = OMIT,
        resource_sub_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TbResourceInfo]:
        """
        Create the Resource using multipart file upload.

        Resource combination of the title with the key is unique in the scope of tenant.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        resource_type : str
            Resource type.

        file : core.File
            See core.File for more documentation

        title : typing.Optional[str]
            Resource title.

        descriptor : typing.Optional[str]
            Resource descriptor (JSON).

        resource_sub_type : typing.Optional[str]
            Resource sub type.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TbResourceInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/resource/upload",
            method="POST",
            data={
                "title": title,
                "resourceType": resource_type,
                "descriptor": descriptor,
                "resourceSubType": resource_sub_type,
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

    @contextlib.asynccontextmanager
    async def download_resource_if_changed(
        self,
        resource_type: DownloadResourceIfChangedRequestResourceType,
        scope: DownloadResourceIfChangedRequestScope,
        key: str,
        *,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Download resource with a given type and key for the given scope

        Available for any authorized user.

        Parameters
        ----------
        resource_type : DownloadResourceIfChangedRequestResourceType
            Type of the resource

        scope : DownloadResourceIfChangedRequestScope
            Scope of the resource

        key : str
            Key of the resource, e.g. 'extension.js'

        if_none_match : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            OK
        """
        async with self._client_wrapper.httpx_client.stream(
            f"api/resource/{encode_path_param(resource_type)}/{encode_path_param(scope)}/{encode_path_param(key)}",
            method="GET",
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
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

    async def get_resource_info(
        self,
        resource_type: GetResourceInfoRequestResourceType,
        scope: GetResourceInfoRequestScope,
        key: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TbResourceInfo]:
        """
        Get info for the resource with the given type, scope and key. Resource Info is a lightweight object that includes main information about the Resource excluding the heavyweight data.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        resource_type : GetResourceInfoRequestResourceType
            Type of the resource

        scope : GetResourceInfoRequestScope
            Scope of the resource

        key : str
            Key of the resource, e.g. 'extension.js'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TbResourceInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/resource/{encode_path_param(resource_type)}/{encode_path_param(scope)}/{encode_path_param(key)}/info",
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

    async def get_resource_by_id(
        self, resource_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TbResource]:
        """
        Fetch the Resource object based on the provided Resource Id. Resource is a heavyweight object that includes main information about the Resource and also data.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        resource_id : str
            A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TbResource]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/resource/{encode_path_param(resource_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TbResource,
                    parse_obj_as(
                        type_=TbResource,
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

    async def delete_resource(
        self,
        resource_id: str,
        *,
        force: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[TbResourceDeleteResult]:
        """
        Deletes the Resource. Referencing non-existing Resource Id will cause an error.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        resource_id : str
            A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        force : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TbResourceDeleteResult]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/resource/{encode_path_param(resource_id)}",
            method="DELETE",
            params={
                "force": force,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TbResourceDeleteResult,
                    parse_obj_as(
                        type_=TbResourceDeleteResult,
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
    async def download_resource(
        self, resource_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Download Resource based on the provided Resource Id.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        resource_id : str
            A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            OK
        """
        async with self._client_wrapper.httpx_client.stream(
            f"api/resource/{encode_path_param(resource_id)}/download",
            method="GET",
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

    async def get_tenant_resources(
        self,
        *,
        page_size: int,
        page: int,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetTenantResourcesRequestSortProperty] = None,
        sort_order: typing.Optional[GetTenantResourcesRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PageDataTbResourceInfo]:
        """
        Returns a page of Resource Info objects owned by tenant. You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details. Resource Info is a lightweight object that includes main information about the Resource excluding the heavyweight data.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the resource title.

        sort_property : typing.Optional[GetTenantResourcesRequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetTenantResourcesRequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PageDataTbResourceInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/resource/tenant",
            method="GET",
            params={
                "pageSize": page_size,
                "page": page,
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
    async def download_pkcs12resource_if_changed(
        self,
        resource_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Download Resource based on the provided Resource Id or return 304 status code if resource was not changed.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        resource_id : str
            A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        if_none_match : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            OK
        """
        async with self._client_wrapper.httpx_client.stream(
            f"api/resource/pkcs12/{encode_path_param(resource_id)}/download",
            method="GET",
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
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

    async def get_lwm2m_list_objects(
        self,
        *,
        sort_order: GetLwm2MListObjectsRequestSortOrder,
        sort_property: GetLwm2MListObjectsRequestSortProperty,
        object_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[LwM2MObject]]:
        """
        Returns a page of LwM2M objects parsed from Resources with type 'LWM2M_MODEL' owned by tenant or sysadmin. You can specify parameters to filter the results. LwM2M Object is a object that includes information about the LwM2M model which can be used in transport configuration for the LwM2M device profile.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        sort_order : GetLwm2MListObjectsRequestSortOrder
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        sort_property : GetLwm2MListObjectsRequestSortProperty
            Property of entity to sort by

        object_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            LwM2M Object ids.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LwM2MObject]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/resource/lwm2m",
            method="GET",
            params={
                "sortOrder": sort_order,
                "sortProperty": sort_property,
                "objectIds": object_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LwM2MObject],
                    parse_obj_as(
                        type_=typing.List[LwM2MObject],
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
    async def download_lwm2m_resource_if_changed(
        self,
        resource_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Download Resource based on the provided Resource Id or return 304 status code if resource was not changed.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        resource_id : str
            A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        if_none_match : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            OK
        """
        async with self._client_wrapper.httpx_client.stream(
            f"api/resource/lwm2m/{encode_path_param(resource_id)}/download",
            method="GET",
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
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

    async def get_lwm2m_list_objects_page(
        self,
        *,
        page_size: int,
        page: int,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetLwm2MListObjectsPageRequestSortProperty] = None,
        sort_order: typing.Optional[GetLwm2MListObjectsPageRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[LwM2MObject]]:
        """
        Returns a page of LwM2M objects parsed from Resources with type 'LWM2M_MODEL' owned by tenant or sysadmin. You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details. LwM2M Object is a object that includes information about the LwM2M model which can be used in transport configuration for the LwM2M device profile.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the resource title.

        sort_property : typing.Optional[GetLwm2MListObjectsPageRequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetLwm2MListObjectsPageRequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LwM2MObject]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/resource/lwm2m/page",
            method="GET",
            params={
                "pageSize": page_size,
                "page": page,
                "textSearch": text_search,
                "sortProperty": sort_property,
                "sortOrder": sort_order,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LwM2MObject],
                    parse_obj_as(
                        type_=typing.List[LwM2MObject],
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
    async def download_js_resource_if_changed(
        self,
        resource_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Download Resource based on the provided Resource Id or return 304 status code if resource was not changed.

        Available for any authorized user.

        Parameters
        ----------
        resource_id : str
            A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        if_none_match : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            OK
        """
        async with self._client_wrapper.httpx_client.stream(
            f"api/resource/js/{encode_path_param(resource_id)}/download",
            method="GET",
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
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

    @contextlib.asynccontextmanager
    async def download_jks_resource_if_changed(
        self,
        resource_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Download Resource based on the provided Resource Id or return 304 status code if resource was not changed.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        resource_id : str
            A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        if_none_match : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]
            OK
        """
        async with self._client_wrapper.httpx_client.stream(
            f"api/resource/jks/{encode_path_param(resource_id)}/download",
            method="GET",
            headers={
                "If-None-Match": str(if_none_match) if if_none_match is not None else None,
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

    async def get_resource_info_by_id(
        self, resource_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TbResourceInfo]:
        """
        Fetch the Resource Info object based on the provided Resource Id. Resource Info is a lightweight object that includes main information about the Resource excluding the heavyweight data.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        resource_id : str
            A string value representing the resource id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TbResourceInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/resource/info/{encode_path_param(resource_id)}",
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
