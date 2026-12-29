

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.json_node import JsonNode
from ..types.resource_export_data import ResourceExportData
from ..types.tenant_id import TenantId
from ..types.widget_type import WidgetType
from ..types.widget_type_details import WidgetTypeDetails
from ..types.widget_type_id import WidgetTypeId
from ..types.widget_type_info import WidgetTypeInfo
from .raw_client import AsyncRawWidgetTypeControllerClient, RawWidgetTypeControllerClient
from .types.get_bundle_widget_types_infos_request_deprecated_filter import (
    GetBundleWidgetTypesInfosRequestDeprecatedFilter,
)
from .types.get_bundle_widget_types_infos_request_sort_order import GetBundleWidgetTypesInfosRequestSortOrder
from .types.get_bundle_widget_types_infos_request_sort_property import GetBundleWidgetTypesInfosRequestSortProperty
from .types.get_bundle_widget_types_infos_request_widget_type_list_item import (
    GetBundleWidgetTypesInfosRequestWidgetTypeListItem,
)
from .types.get_bundle_widget_types_infos_response import GetBundleWidgetTypesInfosResponse
from .types.get_bundle_widget_types_request_deprecated_filter import GetBundleWidgetTypesRequestDeprecatedFilter
from .types.get_bundle_widget_types_request_sort_order import GetBundleWidgetTypesRequestSortOrder
from .types.get_bundle_widget_types_request_sort_property import GetBundleWidgetTypesRequestSortProperty
from .types.get_bundle_widget_types_request_widget_type_list_item import GetBundleWidgetTypesRequestWidgetTypeListItem
from .types.get_bundle_widget_types_response import GetBundleWidgetTypesResponse


OMIT = typing.cast(typing.Any, ...)


class WidgetTypeControllerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWidgetTypeControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWidgetTypeControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWidgetTypeControllerClient
        """
        return self._raw_client

    def get_widget_type_by_bundle_alias_and_type_alias(
        self,
        *,
        is_system: bool,
        bundle_alias: str,
        alias: str,
        fqn: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WidgetType:
        """
        Get the Widget Type by FQN. Widget Type represents the template for widget creation. Widget Type and Widget are similar to class and object in OOP theory.

        Available for any authorized user.

        Parameters
        ----------
        is_system : bool
            System or Tenant

        bundle_alias : str
            Widget Bundle alias

        alias : str
            Widget Type alias

        fqn : str
            Widget Type fqn

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WidgetType
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.widget_type_controller.get_widget_type_by_bundle_alias_and_type_alias(
            is_system=True,
            bundle_alias="bundleAlias",
            alias="alias",
            fqn="fqn",
        )
        """
        _response = self._raw_client.get_widget_type_by_bundle_alias_and_type_alias(
            is_system=is_system, bundle_alias=bundle_alias, alias=alias, fqn=fqn, request_options=request_options
        )
        return _response.data

    def save_widget_type(
        self,
        *,
        update_existing_by_fqn: typing.Optional[bool] = None,
        fqn: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        deprecated: typing.Optional[bool] = OMIT,
        image: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        descriptor: typing.Optional[JsonNode] = OMIT,
        resources: typing.Optional[typing.Sequence[ResourceExportData]] = OMIT,
        id: typing.Optional[WidgetTypeId] = OMIT,
        created_time: typing.Optional[int] = OMIT,
        tenant_id: typing.Optional[TenantId] = OMIT,
        scada: typing.Optional[bool] = OMIT,
        version: typing.Optional[int] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WidgetTypeDetails:
        """
        Create or update the Widget Type. Widget Type represents the template for widget creation. Widget Type and Widget are similar to class and object in OOP theory. When creating the Widget Type, platform generates Widget Type Id as [time-based UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier#Version_1_(date-time_and_MAC_address)). The newly created Widget Type Id will be present in the response. Specify existing Widget Type id to update the Widget Type. Referencing non-existing Widget Type Id will cause 'Not Found' error.

        Widget Type fqn is unique in the scope of System or Tenant. Special Tenant Id '13814000-1dd2-11b2-8080-808080808080' is automatically used if the create request is sent by user with 'SYS_ADMIN' authority.Remove 'id', 'tenantId' rom the request body example (below) to create new Widget Type entity.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        update_existing_by_fqn : typing.Optional[bool]
            Optional boolean parameter indicating whether to update existing widget type by FQN if present instead of creating new one

        fqn : typing.Optional[str]
            Unique FQN that is used in dashboards as a reference widget type

        name : typing.Optional[str]
            Widget name used in search and UI

        deprecated : typing.Optional[bool]
            Whether widget type is deprecated.

        image : typing.Optional[str]
            Relative or external image URL. Replaced with image data URL (Base64) in case of relative URL and 'inlineImages' option enabled.

        description : typing.Optional[str]
            Description of the widget

        descriptor : typing.Optional[JsonNode]
            Complex JSON object that describes the widget type

        resources : typing.Optional[typing.Sequence[ResourceExportData]]

        id : typing.Optional[WidgetTypeId]
            JSON object with the Widget Type Id. Specify this field to update the Widget Type. Referencing non-existing Widget Type Id will cause error. Omit this field to create new Widget Type.

        created_time : typing.Optional[int]
            Timestamp of the Widget Type creation, in milliseconds

        tenant_id : typing.Optional[TenantId]
            JSON object with Tenant Id.

        scada : typing.Optional[bool]
            Whether widget type is SCADA symbol.

        version : typing.Optional[int]

        tags : typing.Optional[typing.Sequence[str]]
            Tags of the widget type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WidgetTypeDetails
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.widget_type_controller.save_widget_type()
        """
        _response = self._raw_client.save_widget_type(
            update_existing_by_fqn=update_existing_by_fqn,
            fqn=fqn,
            name=name,
            deprecated=deprecated,
            image=image,
            description=description,
            descriptor=descriptor,
            resources=resources,
            id=id,
            created_time=created_time,
            tenant_id=tenant_id,
            scada=scada,
            version=version,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    def get_bundle_widget_types(
        self,
        *,
        widgets_bundle_id: str,
        page_size: int,
        page: int,
        is_system: bool,
        bundle_alias: str,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetBundleWidgetTypesRequestSortProperty] = None,
        sort_order: typing.Optional[GetBundleWidgetTypesRequestSortOrder] = None,
        tenant_only: typing.Optional[bool] = None,
        full_search: typing.Optional[bool] = None,
        deprecated_filter: typing.Optional[GetBundleWidgetTypesRequestDeprecatedFilter] = None,
        widget_type_list: typing.Optional[
            typing.Union[
                GetBundleWidgetTypesRequestWidgetTypeListItem,
                typing.Sequence[GetBundleWidgetTypesRequestWidgetTypeListItem],
            ]
        ] = None,
        scada_first: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetBundleWidgetTypesResponse:
        """
        Returns an array of Widget Type objects that belong to specified Widget Bundle.Widget Type represents the template for widget creation. Widget Type and Widget are similar to class and object in OOP theory.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        widgets_bundle_id : str
            Widget Bundle Id

        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        is_system : bool
            System or Tenant

        bundle_alias : str
            Widget Bundle alias

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the widget type name.

        sort_property : typing.Optional[GetBundleWidgetTypesRequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetBundleWidgetTypesRequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        tenant_only : typing.Optional[bool]
            Optional boolean parameter indicating whether only tenant widget types should be returned

        full_search : typing.Optional[bool]
            Optional boolean parameter indicating whether search widgets by description not only by name

        deprecated_filter : typing.Optional[GetBundleWidgetTypesRequestDeprecatedFilter]
            Optional string parameter indicating whether to include deprecated widgets

        widget_type_list : typing.Optional[typing.Union[GetBundleWidgetTypesRequestWidgetTypeListItem, typing.Sequence[GetBundleWidgetTypesRequestWidgetTypeListItem]]]
            A list of string values separated by comma ',' representing one of the widget type value

        scada_first : typing.Optional[bool]
            Optional boolean parameter indicating whether to fetch SCADA symbol widgets first

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetBundleWidgetTypesResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.widget_type_controller.get_bundle_widget_types(
            widgets_bundle_id="widgetsBundleId",
            page_size=1,
            page=1,
            is_system=True,
            bundle_alias="bundleAlias",
        )
        """
        _response = self._raw_client.get_bundle_widget_types(
            widgets_bundle_id=widgets_bundle_id,
            page_size=page_size,
            page=page,
            is_system=is_system,
            bundle_alias=bundle_alias,
            text_search=text_search,
            sort_property=sort_property,
            sort_order=sort_order,
            tenant_only=tenant_only,
            full_search=full_search,
            deprecated_filter=deprecated_filter,
            widget_type_list=widget_type_list,
            scada_first=scada_first,
            request_options=request_options,
        )
        return _response.data

    def get_bundle_widget_types_infos(
        self,
        *,
        widgets_bundle_id: str,
        page_size: int,
        page: int,
        is_system: bool,
        bundle_alias: str,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetBundleWidgetTypesInfosRequestSortProperty] = None,
        sort_order: typing.Optional[GetBundleWidgetTypesInfosRequestSortOrder] = None,
        full_search: typing.Optional[bool] = None,
        deprecated_filter: typing.Optional[GetBundleWidgetTypesInfosRequestDeprecatedFilter] = None,
        widget_type_list: typing.Optional[
            typing.Union[
                GetBundleWidgetTypesInfosRequestWidgetTypeListItem,
                typing.Sequence[GetBundleWidgetTypesInfosRequestWidgetTypeListItem],
            ]
        ] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetBundleWidgetTypesInfosResponse:
        """
        Get the Widget Type Info objects based on the provided parameters. Widget Type Info is a lightweight object that represents Widget Type but does not contain the heavyweight widget descriptor JSON

        Available for any authorized user.

        Parameters
        ----------
        widgets_bundle_id : str
            Widget Bundle Id

        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        is_system : bool
            System or Tenant

        bundle_alias : str
            Widget Bundle alias

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the widget type name.

        sort_property : typing.Optional[GetBundleWidgetTypesInfosRequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetBundleWidgetTypesInfosRequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        full_search : typing.Optional[bool]
            Optional boolean parameter indicating whether search widgets by description not only by name

        deprecated_filter : typing.Optional[GetBundleWidgetTypesInfosRequestDeprecatedFilter]
            Optional string parameter indicating whether to include deprecated widgets

        widget_type_list : typing.Optional[typing.Union[GetBundleWidgetTypesInfosRequestWidgetTypeListItem, typing.Sequence[GetBundleWidgetTypesInfosRequestWidgetTypeListItem]]]
            A list of string values separated by comma ',' representing one of the widget type value

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetBundleWidgetTypesInfosResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.widget_type_controller.get_bundle_widget_types_infos(
            widgets_bundle_id="widgetsBundleId",
            page_size=1,
            page=1,
            is_system=True,
            bundle_alias="bundleAlias",
        )
        """
        _response = self._raw_client.get_bundle_widget_types_infos(
            widgets_bundle_id=widgets_bundle_id,
            page_size=page_size,
            page=page,
            is_system=is_system,
            bundle_alias=bundle_alias,
            text_search=text_search,
            sort_property=sort_property,
            sort_order=sort_order,
            full_search=full_search,
            deprecated_filter=deprecated_filter,
            widget_type_list=widget_type_list,
            request_options=request_options,
        )
        return _response.data

    def get_bundle_widget_types_details(
        self,
        *,
        widgets_bundle_id: str,
        is_system: bool,
        bundle_alias: str,
        include_resources: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[WidgetTypeDetails]:
        """
        Returns an array of Widget Type Details objects that belong to specified Widget Bundle.Widget Type Details extend Widget Type and add image and description properties. Those properties are useful to edit the Widget Type but they are not required for Dashboard rendering.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        widgets_bundle_id : str
            Widget Bundle Id

        is_system : bool
            System or Tenant

        bundle_alias : str
            Widget Bundle alias

        include_resources : typing.Optional[bool]
            Export used resources and replace resource links with resource metadata

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[WidgetTypeDetails]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.widget_type_controller.get_bundle_widget_types_details(
            widgets_bundle_id="widgetsBundleId",
            is_system=True,
            bundle_alias="bundleAlias",
        )
        """
        _response = self._raw_client.get_bundle_widget_types_details(
            widgets_bundle_id=widgets_bundle_id,
            is_system=is_system,
            bundle_alias=bundle_alias,
            include_resources=include_resources,
            request_options=request_options,
        )
        return _response.data

    def get_widget_type_info_by_id(
        self, widget_type_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WidgetTypeInfo:
        """
        Get the Widget Type Info based on the provided Widget Type Id. Widget Type Details extend Widget Type and add image and description properties. Those properties are useful to edit the Widget Type but they are not required for Dashboard rendering.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        widget_type_id : str
            A string value representing the widget type id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WidgetTypeInfo
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.widget_type_controller.get_widget_type_info_by_id(
            widget_type_id="widgetTypeId",
        )
        """
        _response = self._raw_client.get_widget_type_info_by_id(widget_type_id, request_options=request_options)
        return _response.data

    def get_bundle_widget_type_fqns(
        self, *, widgets_bundle_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Returns an array of Widget Type fqns that belong to specified Widget Bundle.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        widgets_bundle_id : str
            Widget Bundle Id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.widget_type_controller.get_bundle_widget_type_fqns(
            widgets_bundle_id="widgetsBundleId",
        )
        """
        _response = self._raw_client.get_bundle_widget_type_fqns(
            widgets_bundle_id=widgets_bundle_id, request_options=request_options
        )
        return _response.data

    def get_widget_type_by_id(
        self,
        widget_type_id: str,
        *,
        include_resources: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WidgetTypeDetails:
        """
        Get the Widget Type Details based on the provided Widget Type Id. Widget Type Details extend Widget Type and add image and description properties. Those properties are useful to edit the Widget Type but they are not required for Dashboard rendering.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        widget_type_id : str
            A string value representing the widget type id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        include_resources : typing.Optional[bool]
            Export used resources and replace resource links with resource metadata

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WidgetTypeDetails
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.widget_type_controller.get_widget_type_by_id(
            widget_type_id="widgetTypeId",
        )
        """
        _response = self._raw_client.get_widget_type_by_id(
            widget_type_id, include_resources=include_resources, request_options=request_options
        )
        return _response.data

    def delete_widget_type(
        self, widget_type_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes the  Widget Type. Referencing non-existing Widget Type Id will cause an error.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        widget_type_id : str
            A string value representing the widget type id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.widget_type_controller.delete_widget_type(
            widget_type_id="widgetTypeId",
        )
        """
        _response = self._raw_client.delete_widget_type(widget_type_id, request_options=request_options)
        return _response.data


class AsyncWidgetTypeControllerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWidgetTypeControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWidgetTypeControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWidgetTypeControllerClient
        """
        return self._raw_client

    async def get_widget_type_by_bundle_alias_and_type_alias(
        self,
        *,
        is_system: bool,
        bundle_alias: str,
        alias: str,
        fqn: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WidgetType:
        """
        Get the Widget Type by FQN. Widget Type represents the template for widget creation. Widget Type and Widget are similar to class and object in OOP theory.

        Available for any authorized user.

        Parameters
        ----------
        is_system : bool
            System or Tenant

        bundle_alias : str
            Widget Bundle alias

        alias : str
            Widget Type alias

        fqn : str
            Widget Type fqn

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WidgetType
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.widget_type_controller.get_widget_type_by_bundle_alias_and_type_alias(
                is_system=True,
                bundle_alias="bundleAlias",
                alias="alias",
                fqn="fqn",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_widget_type_by_bundle_alias_and_type_alias(
            is_system=is_system, bundle_alias=bundle_alias, alias=alias, fqn=fqn, request_options=request_options
        )
        return _response.data

    async def save_widget_type(
        self,
        *,
        update_existing_by_fqn: typing.Optional[bool] = None,
        fqn: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        deprecated: typing.Optional[bool] = OMIT,
        image: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        descriptor: typing.Optional[JsonNode] = OMIT,
        resources: typing.Optional[typing.Sequence[ResourceExportData]] = OMIT,
        id: typing.Optional[WidgetTypeId] = OMIT,
        created_time: typing.Optional[int] = OMIT,
        tenant_id: typing.Optional[TenantId] = OMIT,
        scada: typing.Optional[bool] = OMIT,
        version: typing.Optional[int] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WidgetTypeDetails:
        """
        Create or update the Widget Type. Widget Type represents the template for widget creation. Widget Type and Widget are similar to class and object in OOP theory. When creating the Widget Type, platform generates Widget Type Id as [time-based UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier#Version_1_(date-time_and_MAC_address)). The newly created Widget Type Id will be present in the response. Specify existing Widget Type id to update the Widget Type. Referencing non-existing Widget Type Id will cause 'Not Found' error.

        Widget Type fqn is unique in the scope of System or Tenant. Special Tenant Id '13814000-1dd2-11b2-8080-808080808080' is automatically used if the create request is sent by user with 'SYS_ADMIN' authority.Remove 'id', 'tenantId' rom the request body example (below) to create new Widget Type entity.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        update_existing_by_fqn : typing.Optional[bool]
            Optional boolean parameter indicating whether to update existing widget type by FQN if present instead of creating new one

        fqn : typing.Optional[str]
            Unique FQN that is used in dashboards as a reference widget type

        name : typing.Optional[str]
            Widget name used in search and UI

        deprecated : typing.Optional[bool]
            Whether widget type is deprecated.

        image : typing.Optional[str]
            Relative or external image URL. Replaced with image data URL (Base64) in case of relative URL and 'inlineImages' option enabled.

        description : typing.Optional[str]
            Description of the widget

        descriptor : typing.Optional[JsonNode]
            Complex JSON object that describes the widget type

        resources : typing.Optional[typing.Sequence[ResourceExportData]]

        id : typing.Optional[WidgetTypeId]
            JSON object with the Widget Type Id. Specify this field to update the Widget Type. Referencing non-existing Widget Type Id will cause error. Omit this field to create new Widget Type.

        created_time : typing.Optional[int]
            Timestamp of the Widget Type creation, in milliseconds

        tenant_id : typing.Optional[TenantId]
            JSON object with Tenant Id.

        scada : typing.Optional[bool]
            Whether widget type is SCADA symbol.

        version : typing.Optional[int]

        tags : typing.Optional[typing.Sequence[str]]
            Tags of the widget type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WidgetTypeDetails
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.widget_type_controller.save_widget_type()


        asyncio.run(main())
        """
        _response = await self._raw_client.save_widget_type(
            update_existing_by_fqn=update_existing_by_fqn,
            fqn=fqn,
            name=name,
            deprecated=deprecated,
            image=image,
            description=description,
            descriptor=descriptor,
            resources=resources,
            id=id,
            created_time=created_time,
            tenant_id=tenant_id,
            scada=scada,
            version=version,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    async def get_bundle_widget_types(
        self,
        *,
        widgets_bundle_id: str,
        page_size: int,
        page: int,
        is_system: bool,
        bundle_alias: str,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetBundleWidgetTypesRequestSortProperty] = None,
        sort_order: typing.Optional[GetBundleWidgetTypesRequestSortOrder] = None,
        tenant_only: typing.Optional[bool] = None,
        full_search: typing.Optional[bool] = None,
        deprecated_filter: typing.Optional[GetBundleWidgetTypesRequestDeprecatedFilter] = None,
        widget_type_list: typing.Optional[
            typing.Union[
                GetBundleWidgetTypesRequestWidgetTypeListItem,
                typing.Sequence[GetBundleWidgetTypesRequestWidgetTypeListItem],
            ]
        ] = None,
        scada_first: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetBundleWidgetTypesResponse:
        """
        Returns an array of Widget Type objects that belong to specified Widget Bundle.Widget Type represents the template for widget creation. Widget Type and Widget are similar to class and object in OOP theory.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        widgets_bundle_id : str
            Widget Bundle Id

        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        is_system : bool
            System or Tenant

        bundle_alias : str
            Widget Bundle alias

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the widget type name.

        sort_property : typing.Optional[GetBundleWidgetTypesRequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetBundleWidgetTypesRequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        tenant_only : typing.Optional[bool]
            Optional boolean parameter indicating whether only tenant widget types should be returned

        full_search : typing.Optional[bool]
            Optional boolean parameter indicating whether search widgets by description not only by name

        deprecated_filter : typing.Optional[GetBundleWidgetTypesRequestDeprecatedFilter]
            Optional string parameter indicating whether to include deprecated widgets

        widget_type_list : typing.Optional[typing.Union[GetBundleWidgetTypesRequestWidgetTypeListItem, typing.Sequence[GetBundleWidgetTypesRequestWidgetTypeListItem]]]
            A list of string values separated by comma ',' representing one of the widget type value

        scada_first : typing.Optional[bool]
            Optional boolean parameter indicating whether to fetch SCADA symbol widgets first

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetBundleWidgetTypesResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.widget_type_controller.get_bundle_widget_types(
                widgets_bundle_id="widgetsBundleId",
                page_size=1,
                page=1,
                is_system=True,
                bundle_alias="bundleAlias",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_bundle_widget_types(
            widgets_bundle_id=widgets_bundle_id,
            page_size=page_size,
            page=page,
            is_system=is_system,
            bundle_alias=bundle_alias,
            text_search=text_search,
            sort_property=sort_property,
            sort_order=sort_order,
            tenant_only=tenant_only,
            full_search=full_search,
            deprecated_filter=deprecated_filter,
            widget_type_list=widget_type_list,
            scada_first=scada_first,
            request_options=request_options,
        )
        return _response.data

    async def get_bundle_widget_types_infos(
        self,
        *,
        widgets_bundle_id: str,
        page_size: int,
        page: int,
        is_system: bool,
        bundle_alias: str,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetBundleWidgetTypesInfosRequestSortProperty] = None,
        sort_order: typing.Optional[GetBundleWidgetTypesInfosRequestSortOrder] = None,
        full_search: typing.Optional[bool] = None,
        deprecated_filter: typing.Optional[GetBundleWidgetTypesInfosRequestDeprecatedFilter] = None,
        widget_type_list: typing.Optional[
            typing.Union[
                GetBundleWidgetTypesInfosRequestWidgetTypeListItem,
                typing.Sequence[GetBundleWidgetTypesInfosRequestWidgetTypeListItem],
            ]
        ] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetBundleWidgetTypesInfosResponse:
        """
        Get the Widget Type Info objects based on the provided parameters. Widget Type Info is a lightweight object that represents Widget Type but does not contain the heavyweight widget descriptor JSON

        Available for any authorized user.

        Parameters
        ----------
        widgets_bundle_id : str
            Widget Bundle Id

        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        is_system : bool
            System or Tenant

        bundle_alias : str
            Widget Bundle alias

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the widget type name.

        sort_property : typing.Optional[GetBundleWidgetTypesInfosRequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetBundleWidgetTypesInfosRequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        full_search : typing.Optional[bool]
            Optional boolean parameter indicating whether search widgets by description not only by name

        deprecated_filter : typing.Optional[GetBundleWidgetTypesInfosRequestDeprecatedFilter]
            Optional string parameter indicating whether to include deprecated widgets

        widget_type_list : typing.Optional[typing.Union[GetBundleWidgetTypesInfosRequestWidgetTypeListItem, typing.Sequence[GetBundleWidgetTypesInfosRequestWidgetTypeListItem]]]
            A list of string values separated by comma ',' representing one of the widget type value

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetBundleWidgetTypesInfosResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.widget_type_controller.get_bundle_widget_types_infos(
                widgets_bundle_id="widgetsBundleId",
                page_size=1,
                page=1,
                is_system=True,
                bundle_alias="bundleAlias",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_bundle_widget_types_infos(
            widgets_bundle_id=widgets_bundle_id,
            page_size=page_size,
            page=page,
            is_system=is_system,
            bundle_alias=bundle_alias,
            text_search=text_search,
            sort_property=sort_property,
            sort_order=sort_order,
            full_search=full_search,
            deprecated_filter=deprecated_filter,
            widget_type_list=widget_type_list,
            request_options=request_options,
        )
        return _response.data

    async def get_bundle_widget_types_details(
        self,
        *,
        widgets_bundle_id: str,
        is_system: bool,
        bundle_alias: str,
        include_resources: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[WidgetTypeDetails]:
        """
        Returns an array of Widget Type Details objects that belong to specified Widget Bundle.Widget Type Details extend Widget Type and add image and description properties. Those properties are useful to edit the Widget Type but they are not required for Dashboard rendering.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        widgets_bundle_id : str
            Widget Bundle Id

        is_system : bool
            System or Tenant

        bundle_alias : str
            Widget Bundle alias

        include_resources : typing.Optional[bool]
            Export used resources and replace resource links with resource metadata

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[WidgetTypeDetails]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.widget_type_controller.get_bundle_widget_types_details(
                widgets_bundle_id="widgetsBundleId",
                is_system=True,
                bundle_alias="bundleAlias",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_bundle_widget_types_details(
            widgets_bundle_id=widgets_bundle_id,
            is_system=is_system,
            bundle_alias=bundle_alias,
            include_resources=include_resources,
            request_options=request_options,
        )
        return _response.data

    async def get_widget_type_info_by_id(
        self, widget_type_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WidgetTypeInfo:
        """
        Get the Widget Type Info based on the provided Widget Type Id. Widget Type Details extend Widget Type and add image and description properties. Those properties are useful to edit the Widget Type but they are not required for Dashboard rendering.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        widget_type_id : str
            A string value representing the widget type id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WidgetTypeInfo
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.widget_type_controller.get_widget_type_info_by_id(
                widget_type_id="widgetTypeId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_widget_type_info_by_id(widget_type_id, request_options=request_options)
        return _response.data

    async def get_bundle_widget_type_fqns(
        self, *, widgets_bundle_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Returns an array of Widget Type fqns that belong to specified Widget Bundle.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        widgets_bundle_id : str
            Widget Bundle Id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.widget_type_controller.get_bundle_widget_type_fqns(
                widgets_bundle_id="widgetsBundleId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_bundle_widget_type_fqns(
            widgets_bundle_id=widgets_bundle_id, request_options=request_options
        )
        return _response.data

    async def get_widget_type_by_id(
        self,
        widget_type_id: str,
        *,
        include_resources: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WidgetTypeDetails:
        """
        Get the Widget Type Details based on the provided Widget Type Id. Widget Type Details extend Widget Type and add image and description properties. Those properties are useful to edit the Widget Type but they are not required for Dashboard rendering.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        widget_type_id : str
            A string value representing the widget type id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        include_resources : typing.Optional[bool]
            Export used resources and replace resource links with resource metadata

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WidgetTypeDetails
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.widget_type_controller.get_widget_type_by_id(
                widget_type_id="widgetTypeId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_widget_type_by_id(
            widget_type_id, include_resources=include_resources, request_options=request_options
        )
        return _response.data

    async def delete_widget_type(
        self, widget_type_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes the  Widget Type. Referencing non-existing Widget Type Id will cause an error.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        widget_type_id : str
            A string value representing the widget type id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.widget_type_controller.delete_widget_type(
                widget_type_id="widgetTypeId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_widget_type(widget_type_id, request_options=request_options)
        return _response.data
