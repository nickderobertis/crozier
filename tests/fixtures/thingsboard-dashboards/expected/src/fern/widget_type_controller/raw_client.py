

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.json_node import JsonNode
from ..types.resource_export_data import ResourceExportData
from ..types.tenant_id import TenantId
from ..types.widget_type import WidgetType
from ..types.widget_type_details import WidgetTypeDetails
from ..types.widget_type_id import WidgetTypeId
from ..types.widget_type_info import WidgetTypeInfo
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
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawWidgetTypeControllerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_widget_type_by_bundle_alias_and_type_alias(
        self,
        *,
        is_system: bool,
        bundle_alias: str,
        alias: str,
        fqn: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[WidgetType]:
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
        HttpResponse[WidgetType]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/widgetType",
            method="GET",
            params={
                "isSystem": is_system,
                "bundleAlias": bundle_alias,
                "alias": alias,
                "fqn": fqn,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WidgetType,
                    parse_obj_as(
                        type_=WidgetType,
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
    ) -> HttpResponse[WidgetTypeDetails]:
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
        HttpResponse[WidgetTypeDetails]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/widgetType",
            method="POST",
            params={
                "updateExistingByFqn": update_existing_by_fqn,
            },
            json={
                "fqn": fqn,
                "name": name,
                "deprecated": deprecated,
                "image": image,
                "description": description,
                "descriptor": descriptor,
                "resources": convert_and_respect_annotation_metadata(
                    object_=resources, annotation=typing.Sequence[ResourceExportData], direction="write"
                ),
                "id": convert_and_respect_annotation_metadata(object_=id, annotation=WidgetTypeId, direction="write"),
                "createdTime": created_time,
                "tenantId": convert_and_respect_annotation_metadata(
                    object_=tenant_id, annotation=TenantId, direction="write"
                ),
                "scada": scada,
                "version": version,
                "tags": tags,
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
                    WidgetTypeDetails,
                    parse_obj_as(
                        type_=WidgetTypeDetails,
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
    ) -> HttpResponse[GetBundleWidgetTypesResponse]:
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
        HttpResponse[GetBundleWidgetTypesResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/widgetTypes",
            method="GET",
            params={
                "widgetsBundleId": widgets_bundle_id,
                "pageSize": page_size,
                "page": page,
                "textSearch": text_search,
                "sortProperty": sort_property,
                "sortOrder": sort_order,
                "tenantOnly": tenant_only,
                "fullSearch": full_search,
                "deprecatedFilter": deprecated_filter,
                "widgetTypeList": widget_type_list,
                "scadaFirst": scada_first,
                "isSystem": is_system,
                "bundleAlias": bundle_alias,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetBundleWidgetTypesResponse,
                    parse_obj_as(
                        type_=GetBundleWidgetTypesResponse,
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
    ) -> HttpResponse[GetBundleWidgetTypesInfosResponse]:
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
        HttpResponse[GetBundleWidgetTypesInfosResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/widgetTypesInfos",
            method="GET",
            params={
                "widgetsBundleId": widgets_bundle_id,
                "pageSize": page_size,
                "page": page,
                "textSearch": text_search,
                "sortProperty": sort_property,
                "sortOrder": sort_order,
                "fullSearch": full_search,
                "deprecatedFilter": deprecated_filter,
                "widgetTypeList": widget_type_list,
                "isSystem": is_system,
                "bundleAlias": bundle_alias,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetBundleWidgetTypesInfosResponse,
                    parse_obj_as(
                        type_=GetBundleWidgetTypesInfosResponse,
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

    def get_bundle_widget_types_details(
        self,
        *,
        widgets_bundle_id: str,
        is_system: bool,
        bundle_alias: str,
        include_resources: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[WidgetTypeDetails]]:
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
        HttpResponse[typing.List[WidgetTypeDetails]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/widgetTypesDetails",
            method="GET",
            params={
                "widgetsBundleId": widgets_bundle_id,
                "includeResources": include_resources,
                "isSystem": is_system,
                "bundleAlias": bundle_alias,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[WidgetTypeDetails],
                    parse_obj_as(
                        type_=typing.List[WidgetTypeDetails],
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

    def get_widget_type_info_by_id(
        self, widget_type_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[WidgetTypeInfo]:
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
        HttpResponse[WidgetTypeInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/widgetTypeInfo/{encode_path_param(widget_type_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WidgetTypeInfo,
                    parse_obj_as(
                        type_=WidgetTypeInfo,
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

    def get_bundle_widget_type_fqns(
        self, *, widgets_bundle_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[str]]:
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
        HttpResponse[typing.List[str]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/widgetTypeFqns",
            method="GET",
            params={
                "widgetsBundleId": widgets_bundle_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[str],
                    parse_obj_as(
                        type_=typing.List[str],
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

    def get_widget_type_by_id(
        self,
        widget_type_id: str,
        *,
        include_resources: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[WidgetTypeDetails]:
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
        HttpResponse[WidgetTypeDetails]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/widgetType/{encode_path_param(widget_type_id)}",
            method="GET",
            params={
                "includeResources": include_resources,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WidgetTypeDetails,
                    parse_obj_as(
                        type_=WidgetTypeDetails,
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

    def delete_widget_type(
        self, widget_type_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/widgetType/{encode_path_param(widget_type_id)}",
            method="DELETE",
            request_options=request_options,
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


class AsyncRawWidgetTypeControllerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_widget_type_by_bundle_alias_and_type_alias(
        self,
        *,
        is_system: bool,
        bundle_alias: str,
        alias: str,
        fqn: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[WidgetType]:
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
        AsyncHttpResponse[WidgetType]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/widgetType",
            method="GET",
            params={
                "isSystem": is_system,
                "bundleAlias": bundle_alias,
                "alias": alias,
                "fqn": fqn,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WidgetType,
                    parse_obj_as(
                        type_=WidgetType,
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
    ) -> AsyncHttpResponse[WidgetTypeDetails]:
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
        AsyncHttpResponse[WidgetTypeDetails]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/widgetType",
            method="POST",
            params={
                "updateExistingByFqn": update_existing_by_fqn,
            },
            json={
                "fqn": fqn,
                "name": name,
                "deprecated": deprecated,
                "image": image,
                "description": description,
                "descriptor": descriptor,
                "resources": convert_and_respect_annotation_metadata(
                    object_=resources, annotation=typing.Sequence[ResourceExportData], direction="write"
                ),
                "id": convert_and_respect_annotation_metadata(object_=id, annotation=WidgetTypeId, direction="write"),
                "createdTime": created_time,
                "tenantId": convert_and_respect_annotation_metadata(
                    object_=tenant_id, annotation=TenantId, direction="write"
                ),
                "scada": scada,
                "version": version,
                "tags": tags,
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
                    WidgetTypeDetails,
                    parse_obj_as(
                        type_=WidgetTypeDetails,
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
    ) -> AsyncHttpResponse[GetBundleWidgetTypesResponse]:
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
        AsyncHttpResponse[GetBundleWidgetTypesResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/widgetTypes",
            method="GET",
            params={
                "widgetsBundleId": widgets_bundle_id,
                "pageSize": page_size,
                "page": page,
                "textSearch": text_search,
                "sortProperty": sort_property,
                "sortOrder": sort_order,
                "tenantOnly": tenant_only,
                "fullSearch": full_search,
                "deprecatedFilter": deprecated_filter,
                "widgetTypeList": widget_type_list,
                "scadaFirst": scada_first,
                "isSystem": is_system,
                "bundleAlias": bundle_alias,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetBundleWidgetTypesResponse,
                    parse_obj_as(
                        type_=GetBundleWidgetTypesResponse,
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
    ) -> AsyncHttpResponse[GetBundleWidgetTypesInfosResponse]:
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
        AsyncHttpResponse[GetBundleWidgetTypesInfosResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/widgetTypesInfos",
            method="GET",
            params={
                "widgetsBundleId": widgets_bundle_id,
                "pageSize": page_size,
                "page": page,
                "textSearch": text_search,
                "sortProperty": sort_property,
                "sortOrder": sort_order,
                "fullSearch": full_search,
                "deprecatedFilter": deprecated_filter,
                "widgetTypeList": widget_type_list,
                "isSystem": is_system,
                "bundleAlias": bundle_alias,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetBundleWidgetTypesInfosResponse,
                    parse_obj_as(
                        type_=GetBundleWidgetTypesInfosResponse,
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

    async def get_bundle_widget_types_details(
        self,
        *,
        widgets_bundle_id: str,
        is_system: bool,
        bundle_alias: str,
        include_resources: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[WidgetTypeDetails]]:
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
        AsyncHttpResponse[typing.List[WidgetTypeDetails]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/widgetTypesDetails",
            method="GET",
            params={
                "widgetsBundleId": widgets_bundle_id,
                "includeResources": include_resources,
                "isSystem": is_system,
                "bundleAlias": bundle_alias,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[WidgetTypeDetails],
                    parse_obj_as(
                        type_=typing.List[WidgetTypeDetails],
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

    async def get_widget_type_info_by_id(
        self, widget_type_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[WidgetTypeInfo]:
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
        AsyncHttpResponse[WidgetTypeInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/widgetTypeInfo/{encode_path_param(widget_type_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WidgetTypeInfo,
                    parse_obj_as(
                        type_=WidgetTypeInfo,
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

    async def get_bundle_widget_type_fqns(
        self, *, widgets_bundle_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[str]]:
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
        AsyncHttpResponse[typing.List[str]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/widgetTypeFqns",
            method="GET",
            params={
                "widgetsBundleId": widgets_bundle_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[str],
                    parse_obj_as(
                        type_=typing.List[str],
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

    async def get_widget_type_by_id(
        self,
        widget_type_id: str,
        *,
        include_resources: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[WidgetTypeDetails]:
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
        AsyncHttpResponse[WidgetTypeDetails]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/widgetType/{encode_path_param(widget_type_id)}",
            method="GET",
            params={
                "includeResources": include_resources,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WidgetTypeDetails,
                    parse_obj_as(
                        type_=WidgetTypeDetails,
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

    async def delete_widget_type(
        self, widget_type_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/widgetType/{encode_path_param(widget_type_id)}",
            method="DELETE",
            request_options=request_options,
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
