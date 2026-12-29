

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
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
from .raw_client import AsyncRawTbResourceControllerClient, RawTbResourceControllerClient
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


OMIT = typing.cast(typing.Any, ...)


class TbResourceControllerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTbResourceControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTbResourceControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTbResourceControllerClient
        """
        return self._raw_client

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
    ) -> TbResourceInfo:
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
        TbResourceInfo
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.tb_resource_controller.update_resource_info(
            id_="id",
        )
        """
        _response = self._raw_client.update_resource_info(
            id_,
            id=id,
            created_time=created_time,
            tenant_id=tenant_id,
            title=title,
            resource_type=resource_type,
            resource_sub_type=resource_sub_type,
            resource_key=resource_key,
            public_resource_key=public_resource_key,
            etag=etag,
            file_name=file_name,
            descriptor=descriptor,
            name=name,
            public=public,
            link=link,
            public_link=public_link,
            request_options=request_options,
        )
        return _response.data

    def update_resource_data(
        self, id: str, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> TbResourceInfo:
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
        TbResourceInfo
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.tb_resource_controller.update_resource_data(
            id="id",
        )
        """
        _response = self._raw_client.update_resource_data(id, file=file, request_options=request_options)
        return _response.data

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
    ) -> GetResourcesResponse:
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
        GetResourcesResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.tb_resource_controller.get_resources(
            page_size=1,
            page=1,
            resource_ids=["resourceIds"],
        )
        """
        _response = self._raw_client.get_resources(
            page_size=page_size,
            page=page,
            resource_type=resource_type,
            resource_sub_type=resource_sub_type,
            text_search=text_search,
            sort_property=sort_property,
            sort_order=sort_order,
            resource_ids=resource_ids,
            request_options=request_options,
        )
        return _response.data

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
    ) -> TbResourceInfo:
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
        TbResourceInfo
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.tb_resource_controller.save_resource()
        """
        _response = self._raw_client.save_resource(
            id=id,
            created_time=created_time,
            tenant_id=tenant_id,
            title=title,
            resource_type=resource_type,
            resource_sub_type=resource_sub_type,
            resource_key=resource_key,
            public_resource_key=public_resource_key,
            etag=etag,
            file_name=file_name,
            descriptor=descriptor,
            data=data,
            preview=preview,
            name=name,
            public=public,
            link=link,
            public_link=public_link,
            request_options=request_options,
        )
        return _response.data

    def upload_resource(
        self,
        *,
        resource_type: str,
        file: core.File,
        title: typing.Optional[str] = OMIT,
        descriptor: typing.Optional[str] = OMIT,
        resource_sub_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TbResourceInfo:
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
        TbResourceInfo
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.tb_resource_controller.upload_resource(
            resource_type="resourceType",
        )
        """
        _response = self._raw_client.upload_resource(
            resource_type=resource_type,
            file=file,
            title=title,
            descriptor=descriptor,
            resource_sub_type=resource_sub_type,
            request_options=request_options,
        )
        return _response.data

    def download_resource_if_changed(
        self,
        resource_type: DownloadResourceIfChangedRequestResourceType,
        scope: DownloadResourceIfChangedRequestScope,
        key: str,
        *,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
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
        typing.Iterator[bytes]
            OK
        """
        with self._raw_client.download_resource_if_changed(
            resource_type, scope, key, if_none_match=if_none_match, request_options=request_options
        ) as r:
            yield from r.data

    def get_resource_info(
        self,
        resource_type: GetResourceInfoRequestResourceType,
        scope: GetResourceInfoRequestScope,
        key: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TbResourceInfo:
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
        TbResourceInfo
            OK

        Examples
        --------
        from fern.tb_resource_controller import (
            GetResourceInfoRequestResourceType,
            GetResourceInfoRequestScope,
        )

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.tb_resource_controller.get_resource_info(
            resource_type=GetResourceInfoRequestResourceType.LWM2M_MODEL,
            scope=GetResourceInfoRequestScope.SYSTEM,
            key="key",
        )
        """
        _response = self._raw_client.get_resource_info(resource_type, scope, key, request_options=request_options)
        return _response.data

    def get_resource_by_id(
        self, resource_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TbResource:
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
        TbResource
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.tb_resource_controller.get_resource_by_id(
            resource_id="resourceId",
        )
        """
        _response = self._raw_client.get_resource_by_id(resource_id, request_options=request_options)
        return _response.data

    def delete_resource(
        self,
        resource_id: str,
        *,
        force: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TbResourceDeleteResult:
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
        TbResourceDeleteResult
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.tb_resource_controller.delete_resource(
            resource_id="resourceId",
        )
        """
        _response = self._raw_client.delete_resource(resource_id, force=force, request_options=request_options)
        return _response.data

    def download_resource(
        self, resource_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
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
        typing.Iterator[bytes]
            OK
        """
        with self._raw_client.download_resource(resource_id, request_options=request_options) as r:
            yield from r.data

    def get_tenant_resources(
        self,
        *,
        page_size: int,
        page: int,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetTenantResourcesRequestSortProperty] = None,
        sort_order: typing.Optional[GetTenantResourcesRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageDataTbResourceInfo:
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
        PageDataTbResourceInfo
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.tb_resource_controller.get_tenant_resources(
            page_size=1,
            page=1,
        )
        """
        _response = self._raw_client.get_tenant_resources(
            page_size=page_size,
            page=page,
            text_search=text_search,
            sort_property=sort_property,
            sort_order=sort_order,
            request_options=request_options,
        )
        return _response.data

    def download_pkcs12resource_if_changed(
        self,
        resource_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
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
        typing.Iterator[bytes]
            OK
        """
        with self._raw_client.download_pkcs12resource_if_changed(
            resource_id, if_none_match=if_none_match, request_options=request_options
        ) as r:
            yield from r.data

    def get_lwm2m_list_objects(
        self,
        *,
        sort_order: GetLwm2MListObjectsRequestSortOrder,
        sort_property: GetLwm2MListObjectsRequestSortProperty,
        object_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LwM2MObject]:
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
        typing.List[LwM2MObject]
            OK

        Examples
        --------
        from fern.tb_resource_controller import (
            GetLwm2MListObjectsRequestSortOrder,
            GetLwm2MListObjectsRequestSortProperty,
        )

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.tb_resource_controller.get_lwm2m_list_objects(
            sort_order=GetLwm2MListObjectsRequestSortOrder.ASC,
            sort_property=GetLwm2MListObjectsRequestSortProperty.ID,
            object_ids=["objectIds"],
        )
        """
        _response = self._raw_client.get_lwm2m_list_objects(
            sort_order=sort_order, sort_property=sort_property, object_ids=object_ids, request_options=request_options
        )
        return _response.data

    def download_lwm2m_resource_if_changed(
        self,
        resource_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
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
        typing.Iterator[bytes]
            OK
        """
        with self._raw_client.download_lwm2m_resource_if_changed(
            resource_id, if_none_match=if_none_match, request_options=request_options
        ) as r:
            yield from r.data

    def get_lwm2m_list_objects_page(
        self,
        *,
        page_size: int,
        page: int,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetLwm2MListObjectsPageRequestSortProperty] = None,
        sort_order: typing.Optional[GetLwm2MListObjectsPageRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LwM2MObject]:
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
        typing.List[LwM2MObject]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.tb_resource_controller.get_lwm2m_list_objects_page(
            page_size=1,
            page=1,
        )
        """
        _response = self._raw_client.get_lwm2m_list_objects_page(
            page_size=page_size,
            page=page,
            text_search=text_search,
            sort_property=sort_property,
            sort_order=sort_order,
            request_options=request_options,
        )
        return _response.data

    def download_js_resource_if_changed(
        self,
        resource_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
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
        typing.Iterator[bytes]
            OK
        """
        with self._raw_client.download_js_resource_if_changed(
            resource_id, if_none_match=if_none_match, request_options=request_options
        ) as r:
            yield from r.data

    def download_jks_resource_if_changed(
        self,
        resource_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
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
        typing.Iterator[bytes]
            OK
        """
        with self._raw_client.download_jks_resource_if_changed(
            resource_id, if_none_match=if_none_match, request_options=request_options
        ) as r:
            yield from r.data

    def get_resource_info_by_id(
        self, resource_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TbResourceInfo:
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
        TbResourceInfo
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.tb_resource_controller.get_resource_info_by_id(
            resource_id="resourceId",
        )
        """
        _response = self._raw_client.get_resource_info_by_id(resource_id, request_options=request_options)
        return _response.data


class AsyncTbResourceControllerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTbResourceControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTbResourceControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTbResourceControllerClient
        """
        return self._raw_client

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
    ) -> TbResourceInfo:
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
        TbResourceInfo
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.tb_resource_controller.update_resource_info(
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_resource_info(
            id_,
            id=id,
            created_time=created_time,
            tenant_id=tenant_id,
            title=title,
            resource_type=resource_type,
            resource_sub_type=resource_sub_type,
            resource_key=resource_key,
            public_resource_key=public_resource_key,
            etag=etag,
            file_name=file_name,
            descriptor=descriptor,
            name=name,
            public=public,
            link=link,
            public_link=public_link,
            request_options=request_options,
        )
        return _response.data

    async def update_resource_data(
        self, id: str, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> TbResourceInfo:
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
        TbResourceInfo
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.tb_resource_controller.update_resource_data(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_resource_data(id, file=file, request_options=request_options)
        return _response.data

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
    ) -> GetResourcesResponse:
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
        GetResourcesResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.tb_resource_controller.get_resources(
                page_size=1,
                page=1,
                resource_ids=["resourceIds"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_resources(
            page_size=page_size,
            page=page,
            resource_type=resource_type,
            resource_sub_type=resource_sub_type,
            text_search=text_search,
            sort_property=sort_property,
            sort_order=sort_order,
            resource_ids=resource_ids,
            request_options=request_options,
        )
        return _response.data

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
    ) -> TbResourceInfo:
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
        TbResourceInfo
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.tb_resource_controller.save_resource()


        asyncio.run(main())
        """
        _response = await self._raw_client.save_resource(
            id=id,
            created_time=created_time,
            tenant_id=tenant_id,
            title=title,
            resource_type=resource_type,
            resource_sub_type=resource_sub_type,
            resource_key=resource_key,
            public_resource_key=public_resource_key,
            etag=etag,
            file_name=file_name,
            descriptor=descriptor,
            data=data,
            preview=preview,
            name=name,
            public=public,
            link=link,
            public_link=public_link,
            request_options=request_options,
        )
        return _response.data

    async def upload_resource(
        self,
        *,
        resource_type: str,
        file: core.File,
        title: typing.Optional[str] = OMIT,
        descriptor: typing.Optional[str] = OMIT,
        resource_sub_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TbResourceInfo:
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
        TbResourceInfo
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.tb_resource_controller.upload_resource(
                resource_type="resourceType",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_resource(
            resource_type=resource_type,
            file=file,
            title=title,
            descriptor=descriptor,
            resource_sub_type=resource_sub_type,
            request_options=request_options,
        )
        return _response.data

    async def download_resource_if_changed(
        self,
        resource_type: DownloadResourceIfChangedRequestResourceType,
        scope: DownloadResourceIfChangedRequestScope,
        key: str,
        *,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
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
        typing.AsyncIterator[bytes]
            OK
        """
        async with self._raw_client.download_resource_if_changed(
            resource_type, scope, key, if_none_match=if_none_match, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_resource_info(
        self,
        resource_type: GetResourceInfoRequestResourceType,
        scope: GetResourceInfoRequestScope,
        key: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TbResourceInfo:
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
        TbResourceInfo
            OK

        Examples
        --------
        import asyncio

        from fern.tb_resource_controller import (
            GetResourceInfoRequestResourceType,
            GetResourceInfoRequestScope,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.tb_resource_controller.get_resource_info(
                resource_type=GetResourceInfoRequestResourceType.LWM2M_MODEL,
                scope=GetResourceInfoRequestScope.SYSTEM,
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_resource_info(resource_type, scope, key, request_options=request_options)
        return _response.data

    async def get_resource_by_id(
        self, resource_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TbResource:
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
        TbResource
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.tb_resource_controller.get_resource_by_id(
                resource_id="resourceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_resource_by_id(resource_id, request_options=request_options)
        return _response.data

    async def delete_resource(
        self,
        resource_id: str,
        *,
        force: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TbResourceDeleteResult:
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
        TbResourceDeleteResult
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.tb_resource_controller.delete_resource(
                resource_id="resourceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_resource(resource_id, force=force, request_options=request_options)
        return _response.data

    async def download_resource(
        self, resource_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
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
        typing.AsyncIterator[bytes]
            OK
        """
        async with self._raw_client.download_resource(resource_id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_tenant_resources(
        self,
        *,
        page_size: int,
        page: int,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetTenantResourcesRequestSortProperty] = None,
        sort_order: typing.Optional[GetTenantResourcesRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageDataTbResourceInfo:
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
        PageDataTbResourceInfo
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.tb_resource_controller.get_tenant_resources(
                page_size=1,
                page=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tenant_resources(
            page_size=page_size,
            page=page,
            text_search=text_search,
            sort_property=sort_property,
            sort_order=sort_order,
            request_options=request_options,
        )
        return _response.data

    async def download_pkcs12resource_if_changed(
        self,
        resource_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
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
        typing.AsyncIterator[bytes]
            OK
        """
        async with self._raw_client.download_pkcs12resource_if_changed(
            resource_id, if_none_match=if_none_match, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_lwm2m_list_objects(
        self,
        *,
        sort_order: GetLwm2MListObjectsRequestSortOrder,
        sort_property: GetLwm2MListObjectsRequestSortProperty,
        object_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LwM2MObject]:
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
        typing.List[LwM2MObject]
            OK

        Examples
        --------
        import asyncio

        from fern.tb_resource_controller import (
            GetLwm2MListObjectsRequestSortOrder,
            GetLwm2MListObjectsRequestSortProperty,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.tb_resource_controller.get_lwm2m_list_objects(
                sort_order=GetLwm2MListObjectsRequestSortOrder.ASC,
                sort_property=GetLwm2MListObjectsRequestSortProperty.ID,
                object_ids=["objectIds"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_lwm2m_list_objects(
            sort_order=sort_order, sort_property=sort_property, object_ids=object_ids, request_options=request_options
        )
        return _response.data

    async def download_lwm2m_resource_if_changed(
        self,
        resource_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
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
        typing.AsyncIterator[bytes]
            OK
        """
        async with self._raw_client.download_lwm2m_resource_if_changed(
            resource_id, if_none_match=if_none_match, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_lwm2m_list_objects_page(
        self,
        *,
        page_size: int,
        page: int,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetLwm2MListObjectsPageRequestSortProperty] = None,
        sort_order: typing.Optional[GetLwm2MListObjectsPageRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LwM2MObject]:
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
        typing.List[LwM2MObject]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.tb_resource_controller.get_lwm2m_list_objects_page(
                page_size=1,
                page=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_lwm2m_list_objects_page(
            page_size=page_size,
            page=page,
            text_search=text_search,
            sort_property=sort_property,
            sort_order=sort_order,
            request_options=request_options,
        )
        return _response.data

    async def download_js_resource_if_changed(
        self,
        resource_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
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
        typing.AsyncIterator[bytes]
            OK
        """
        async with self._raw_client.download_js_resource_if_changed(
            resource_id, if_none_match=if_none_match, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def download_jks_resource_if_changed(
        self,
        resource_id: str,
        *,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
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
        typing.AsyncIterator[bytes]
            OK
        """
        async with self._raw_client.download_jks_resource_if_changed(
            resource_id, if_none_match=if_none_match, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_resource_info_by_id(
        self, resource_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TbResourceInfo:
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
        TbResourceInfo
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.tb_resource_controller.get_resource_info_by_id(
                resource_id="resourceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_resource_info_by_id(resource_id, request_options=request_options)
        return _response.data
