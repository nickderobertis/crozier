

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
from ..types.dashboard import Dashboard
from ..types.dashboard_id import DashboardId
from ..types.dashboard_info import DashboardInfo
from ..types.home_dashboard_info import HomeDashboardInfo
from ..types.json_node import JsonNode
from ..types.page_data_dashboard_info import PageDataDashboardInfo
from ..types.resource_export_data import ResourceExportData
from ..types.short_customer_info import ShortCustomerInfo
from ..types.tenant_id import TenantId
from .types.get_customer_dashboards_request_sort_order import GetCustomerDashboardsRequestSortOrder
from .types.get_customer_dashboards_request_sort_property import GetCustomerDashboardsRequestSortProperty
from .types.get_edge_dashboards_request_sort_order import GetEdgeDashboardsRequestSortOrder
from .types.get_edge_dashboards_request_sort_property import GetEdgeDashboardsRequestSortProperty
from .types.get_tenant_dashboards1request_sort_order import GetTenantDashboards1RequestSortOrder
from .types.get_tenant_dashboards1request_sort_property import GetTenantDashboards1RequestSortProperty
from .types.get_tenant_dashboards_request_sort_order import GetTenantDashboardsRequestSortOrder
from .types.get_tenant_dashboards_request_sort_property import GetTenantDashboardsRequestSortProperty
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDashboardControllerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_tenant_home_dashboard_info(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[HomeDashboardInfo]:
        """
        Returns the home dashboard info object that is configured as 'homeDashboardId' parameter in the 'additionalInfo' of the corresponding tenant.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HomeDashboardInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/tenant/dashboard/home/info",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HomeDashboardInfo,
                    parse_obj_as(
                        type_=HomeDashboardInfo,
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

    def set_tenant_home_dashboard_info(
        self,
        *,
        dashboard_id: typing.Optional[DashboardId] = OMIT,
        hide_dashboard_toolbar: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Update the home dashboard assignment for the current tenant.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        dashboard_id : typing.Optional[DashboardId]
            JSON object with the dashboard Id.

        hide_dashboard_toolbar : typing.Optional[bool]
            Hide dashboard toolbar flag. Useful for rendering dashboards on mobile.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/tenant/dashboard/home/info",
            method="POST",
            json={
                "dashboardId": convert_and_respect_annotation_metadata(
                    object_=dashboard_id, annotation=DashboardId, direction="write"
                ),
                "hideDashboardToolbar": hide_dashboard_toolbar,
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

    def assign_dashboard_to_edge(
        self, edge_id: str, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Dashboard]:
        """
        Creates assignment of an existing dashboard to an instance of The Edge. Assignment works in async way - first, notification event pushed to edge service queue on platform. Second, remote edge service will receive a copy of assignment dashboard (Edge will receive this instantly, if it's currently connected, or once it's going to be connected to platform). Third, once dashboard will be delivered to edge service, it's going to be available for usage on remote edge instance.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        edge_id : str

        dashboard_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Dashboard]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/edge/{encode_path_param(edge_id)}/dashboard/{encode_path_param(dashboard_id)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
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

    def unassign_dashboard_from_edge(
        self, edge_id: str, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Dashboard]:
        """
        Clears assignment of the dashboard to the edge. Unassignment works in async way - first, 'unassign' notification event pushed to edge queue on platform. Second, remote edge service will receive an 'unassign' command to remove dashboard (Edge will receive this instantly, if it's currently connected, or once it's going to be connected to platform). Third, once 'unassign' command will be delivered to edge service, it's going to remove dashboard locally.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        edge_id : str

        dashboard_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Dashboard]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/edge/{encode_path_param(edge_id)}/dashboard/{encode_path_param(dashboard_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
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

    def save_dashboard(
        self,
        *,
        title: str,
        accept_encoding: typing.Optional[str] = None,
        image: typing.Optional[str] = OMIT,
        mobile_hide: typing.Optional[bool] = OMIT,
        mobile_order: typing.Optional[int] = OMIT,
        configuration: typing.Optional[JsonNode] = OMIT,
        name: typing.Optional[str] = OMIT,
        resources: typing.Optional[typing.Sequence[ResourceExportData]] = OMIT,
        id: typing.Optional[DashboardId] = OMIT,
        created_time: typing.Optional[int] = OMIT,
        tenant_id: typing.Optional[TenantId] = OMIT,
        assigned_customers: typing.Optional[typing.Sequence[ShortCustomerInfo]] = OMIT,
        version: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Create or update the Dashboard. When creating dashboard, platform generates Dashboard Id as [time-based UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier#Version_1_(date-time_and_MAC_address)). The newly created Dashboard id will be present in the response. Specify existing Dashboard id to update the dashboard. Referencing non-existing dashboard Id will cause 'Not Found' error. Remove 'id', 'tenantId' and optionally 'customerId' from the request body example (below) to create new Dashboard entity.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        title : str
            Title of the dashboard.

        accept_encoding : typing.Optional[str]

        image : typing.Optional[str]
            Thumbnail picture for rendering of the dashboards in a grid view on mobile devices.

        mobile_hide : typing.Optional[bool]
            Hide dashboard from mobile devices. Useful if the dashboard is not designed for small screens.

        mobile_order : typing.Optional[int]
            Order on mobile devices. Useful to adjust sorting of the dashboards for mobile applications

        configuration : typing.Optional[JsonNode]
            JSON object with main configuration of the dashboard: layouts, widgets, aliases, etc. The JSON structure of the dashboard configuration is quite complex. The easiest way to learn it is to export existing dashboard to JSON.

        name : typing.Optional[str]
            Same as title of the dashboard. Read-only field. Update the 'title' to change the 'name' of the dashboard.

        resources : typing.Optional[typing.Sequence[ResourceExportData]]

        id : typing.Optional[DashboardId]
            JSON object with the dashboard Id. Specify existing dashboard Id to update the dashboard. Referencing non-existing dashboard id will cause error. Omit this field to create new dashboard.

        created_time : typing.Optional[int]
            Timestamp of the dashboard creation, in milliseconds

        tenant_id : typing.Optional[TenantId]
            JSON object with Tenant Id. Tenant Id of the dashboard can't be changed.

        assigned_customers : typing.Optional[typing.Sequence[ShortCustomerInfo]]
            List of assigned customers with their info.

        version : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/dashboard",
            method="POST",
            json={
                "title": title,
                "image": image,
                "mobileHide": mobile_hide,
                "mobileOrder": mobile_order,
                "configuration": configuration,
                "name": name,
                "resources": convert_and_respect_annotation_metadata(
                    object_=resources, annotation=typing.Sequence[ResourceExportData], direction="write"
                ),
                "id": convert_and_respect_annotation_metadata(object_=id, annotation=DashboardId, direction="write"),
                "createdTime": created_time,
                "tenantId": convert_and_respect_annotation_metadata(
                    object_=tenant_id, annotation=TenantId, direction="write"
                ),
                "assignedCustomers": convert_and_respect_annotation_metadata(
                    object_=assigned_customers, annotation=typing.Sequence[ShortCustomerInfo], direction="write"
                ),
                "version": version,
            },
            headers={
                "content-type": "application/json",
                "Accept-Encoding": str(accept_encoding) if accept_encoding is not None else None,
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

    def update_dashboard_customers(
        self,
        dashboard_id: str,
        *,
        request: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Dashboard]:
        """
        Updates the list of Customers that this Dashboard is assigned to. Removes previous assignments to customers that are not in the provided list. Returns the Dashboard object.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        dashboard_id : str
            A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Dashboard]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/dashboard/{encode_path_param(dashboard_id)}/customers",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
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

    def remove_dashboard_customers(
        self,
        dashboard_id: str,
        *,
        request: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Dashboard]:
        """
        Removes the list of Customers from the existing list of assignments for the Dashboard. Keeps other assignments to customers that are not in the provided list. Returns the Dashboard object.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        dashboard_id : str
            A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Dashboard]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/dashboard/{encode_path_param(dashboard_id)}/customers/remove",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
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

    def add_dashboard_customers(
        self,
        dashboard_id: str,
        *,
        request: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Dashboard]:
        """
        Adds the list of Customers to the existing list of assignments for the Dashboard. Keeps previous assignments to customers that are not in the provided list. Returns the Dashboard object.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        dashboard_id : str
            A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Dashboard]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/dashboard/{encode_path_param(dashboard_id)}/customers/add",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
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

    def assign_dashboard_to_customer(
        self, customer_id: str, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Dashboard]:
        """
        Assign the Dashboard to specified Customer or do nothing if the Dashboard is already assigned to that Customer. Returns the Dashboard object.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        customer_id : str
            A string value representing the customer id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        dashboard_id : str
            A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Dashboard]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/customer/{encode_path_param(customer_id)}/dashboard/{encode_path_param(dashboard_id)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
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

    def unassign_dashboard_from_customer(
        self, customer_id: str, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Dashboard]:
        """
        Unassign the Dashboard from specified Customer or do nothing if the Dashboard is already assigned to that Customer. Returns the Dashboard object.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        customer_id : str
            A string value representing the customer id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        dashboard_id : str
            A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Dashboard]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/customer/{encode_path_param(customer_id)}/dashboard/{encode_path_param(dashboard_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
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

    def assign_dashboard_to_public_customer(
        self, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Dashboard]:
        """
        Assigns the dashboard to a special, auto-generated 'Public' Customer. Once assigned, unauthenticated users may browse the dashboard. This method is useful if you like to embed the dashboard on public web pages to be available for users that are not logged in. Be aware that making the dashboard public does not mean that it automatically makes all devices and assets you use in the dashboard to be public.Use [assign Asset to Public Customer](#!/asset-controller/assignAssetToPublicCustomerUsingPOST) and [assign Device to Public Customer](#!/device-controller/assignDeviceToPublicCustomerUsingPOST) for this purpose. Returns the Dashboard object.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        dashboard_id : str
            A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Dashboard]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/customer/public/dashboard/{encode_path_param(dashboard_id)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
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

    def unassign_dashboard_from_public_customer(
        self, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Dashboard]:
        """
        Unassigns the dashboard from a special, auto-generated 'Public' Customer. Once unassigned, unauthenticated users may no longer browse the dashboard. Returns the Dashboard object.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        dashboard_id : str
            A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Dashboard]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/customer/public/dashboard/{encode_path_param(dashboard_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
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

    def get_tenant_dashboards(
        self,
        tenant_id: str,
        *,
        page_size: int,
        page: int,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetTenantDashboardsRequestSortProperty] = None,
        sort_order: typing.Optional[GetTenantDashboardsRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PageDataDashboardInfo]:
        """
        Returns a page of dashboard info objects owned by tenant. The Dashboard Info object contains lightweight information about the dashboard (e.g. title, image, assigned customers) but does not contain the heavyweight configuration JSON. You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details.

        Available for users with 'SYS_ADMIN' authority.

        Parameters
        ----------
        tenant_id : str
            A string value representing the tenant id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the dashboard title.

        sort_property : typing.Optional[GetTenantDashboardsRequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetTenantDashboardsRequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PageDataDashboardInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/tenant/{encode_path_param(tenant_id)}/dashboards",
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
                    PageDataDashboardInfo,
                    parse_obj_as(
                        type_=PageDataDashboardInfo,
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

    def get_tenant_dashboards1(
        self,
        *,
        page_size: int,
        page: int,
        mobile: typing.Optional[bool] = None,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetTenantDashboards1RequestSortProperty] = None,
        sort_order: typing.Optional[GetTenantDashboards1RequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PageDataDashboardInfo]:
        """
        Returns a page of dashboard info objects owned by the tenant of a current user. The Dashboard Info object contains lightweight information about the dashboard (e.g. title, image, assigned customers) but does not contain the heavyweight configuration JSON. You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        mobile : typing.Optional[bool]
            Exclude dashboards that are hidden for mobile

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the dashboard title.

        sort_property : typing.Optional[GetTenantDashboards1RequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetTenantDashboards1RequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PageDataDashboardInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/tenant/dashboards",
            method="GET",
            params={
                "pageSize": page_size,
                "page": page,
                "mobile": mobile,
                "textSearch": text_search,
                "sortProperty": sort_property,
                "sortOrder": sort_order,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PageDataDashboardInfo,
                    parse_obj_as(
                        type_=PageDataDashboardInfo,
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

    def get_edge_dashboards(
        self,
        edge_id: str,
        *,
        page_size: int,
        page: int,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetEdgeDashboardsRequestSortProperty] = None,
        sort_order: typing.Optional[GetEdgeDashboardsRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PageDataDashboardInfo]:
        """
        Returns a page of dashboard info objects assigned to the specified edge. The Dashboard Info object contains lightweight information about the dashboard (e.g. title, image, assigned customers) but does not contain the heavyweight configuration JSON. You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details.

        Available for users with 'TENANT_ADMIN' or 'CUSTOMER_USER' authority.

        Parameters
        ----------
        edge_id : str
            A string value representing the edge id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the dashboard title.

        sort_property : typing.Optional[GetEdgeDashboardsRequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetEdgeDashboardsRequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PageDataDashboardInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/edge/{encode_path_param(edge_id)}/dashboards",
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
                    PageDataDashboardInfo,
                    parse_obj_as(
                        type_=PageDataDashboardInfo,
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

    def get_dashboards_by_ids(
        self,
        *,
        dashboard_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[DashboardInfo]]:
        """
        Returns a list of DashboardInfo objects based on the provided ids.

        Available for users with 'TENANT_ADMIN' or 'CUSTOMER_USER' authority.

        Parameters
        ----------
        dashboard_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of dashboard ids, separated by comma ','

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[DashboardInfo]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/dashboards",
            method="GET",
            params={
                "dashboardIds": dashboard_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[DashboardInfo],
                    parse_obj_as(
                        type_=typing.List[DashboardInfo],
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

    def get_dashboard_by_id(
        self,
        dashboard_id: str,
        *,
        include_resources: typing.Optional[bool] = None,
        accept_encoding: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Get the dashboard based on 'dashboardId' parameter. The Dashboard object is a heavyweight object that contains information about the dashboard (e.g. title, image, assigned customers) and also configuration JSON (e.g. layouts, widgets, entity aliases).

        Available for users with 'TENANT_ADMIN' or 'CUSTOMER_USER' authority.

        Parameters
        ----------
        dashboard_id : str
            A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        include_resources : typing.Optional[bool]
            Export used resources and replace resource links with resource metadata

        accept_encoding : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/dashboard/{encode_path_param(dashboard_id)}",
            method="GET",
            params={
                "includeResources": include_resources,
            },
            headers={
                "Accept-Encoding": str(accept_encoding) if accept_encoding is not None else None,
            },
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

    def delete_dashboard(
        self, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Delete the Dashboard.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        dashboard_id : str
            A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/dashboard/{encode_path_param(dashboard_id)}",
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

    def get_server_time(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[typing.Any]:
        """
        Get the server time (milliseconds since January 1, 1970 UTC). Used to adjust view of the dashboards according to the difference between browser and server time.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/dashboard/serverTime",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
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

    def get_max_datapoints_limit(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.Any]:
        """
        Get the maximum number of data points that dashboard may request from the server per in a single subscription command. This value impacts the time window behavior. It impacts 'Max values' parameter in case user selects 'None' as 'Data aggregation function'. It also impacts the 'Grouping interval' in case of any other 'Data aggregation function' is selected. The actual value of the limit is configurable in the system configuration file.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Any]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/dashboard/maxDatapointsLimit",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return HttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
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

    def get_dashboard_info_by_id(
        self, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DashboardInfo]:
        """
        Get the information about the dashboard based on 'dashboardId' parameter. The Dashboard Info object contains lightweight information about the dashboard (e.g. title, image, assigned customers) but does not contain the heavyweight configuration JSON.

        Parameters
        ----------
        dashboard_id : str
            A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DashboardInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/dashboard/info/{encode_path_param(dashboard_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DashboardInfo,
                    parse_obj_as(
                        type_=DashboardInfo,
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

    def get_home_dashboard(
        self, *, accept_encoding: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Returns the home dashboard object that is configured as 'homeDashboardId' parameter in the 'additionalInfo' of the User. If 'homeDashboardId' parameter is not set on the User level and the User has authority 'CUSTOMER_USER', check the same parameter for the corresponding Customer. If 'homeDashboardId' parameter is not set on the User and Customer levels then checks the same parameter for the Tenant that owns the user. The Dashboard object is a heavyweight object that contains information about the dashboard (e.g. title, image, assigned customers) and also configuration JSON (e.g. layouts, widgets, entity aliases).

        Available for users with 'TENANT_ADMIN' or 'CUSTOMER_USER' authority.

        Parameters
        ----------
        accept_encoding : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/dashboard/home",
            method="GET",
            headers={
                "Accept-Encoding": str(accept_encoding) if accept_encoding is not None else None,
            },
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

    def get_home_dashboard_info(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[HomeDashboardInfo]:
        """
        Returns the home dashboard info object that is configured as 'homeDashboardId' parameter in the 'additionalInfo' of the User. If 'homeDashboardId' parameter is not set on the User level and the User has authority 'CUSTOMER_USER', check the same parameter for the corresponding Customer. If 'homeDashboardId' parameter is not set on the User and Customer levels then checks the same parameter for the Tenant that owns the user.

        Available for users with 'TENANT_ADMIN' or 'CUSTOMER_USER' authority.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[HomeDashboardInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/dashboard/home/info",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HomeDashboardInfo,
                    parse_obj_as(
                        type_=HomeDashboardInfo,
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

    def get_customer_dashboards(
        self,
        customer_id: str,
        *,
        page_size: int,
        page: int,
        mobile: typing.Optional[bool] = None,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetCustomerDashboardsRequestSortProperty] = None,
        sort_order: typing.Optional[GetCustomerDashboardsRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PageDataDashboardInfo]:
        """
        Returns a page of dashboard info objects owned by the specified customer. The Dashboard Info object contains lightweight information about the dashboard (e.g. title, image, assigned customers) but does not contain the heavyweight configuration JSON. You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details.

        Available for users with 'TENANT_ADMIN' or 'CUSTOMER_USER' authority.

        Parameters
        ----------
        customer_id : str
            A string value representing the customer id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        mobile : typing.Optional[bool]
            Exclude dashboards that are hidden for mobile

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the dashboard title.

        sort_property : typing.Optional[GetCustomerDashboardsRequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetCustomerDashboardsRequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PageDataDashboardInfo]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/customer/{encode_path_param(customer_id)}/dashboards",
            method="GET",
            params={
                "pageSize": page_size,
                "page": page,
                "mobile": mobile,
                "textSearch": text_search,
                "sortProperty": sort_property,
                "sortOrder": sort_order,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PageDataDashboardInfo,
                    parse_obj_as(
                        type_=PageDataDashboardInfo,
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


class AsyncRawDashboardControllerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_tenant_home_dashboard_info(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[HomeDashboardInfo]:
        """
        Returns the home dashboard info object that is configured as 'homeDashboardId' parameter in the 'additionalInfo' of the corresponding tenant.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HomeDashboardInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/tenant/dashboard/home/info",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HomeDashboardInfo,
                    parse_obj_as(
                        type_=HomeDashboardInfo,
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

    async def set_tenant_home_dashboard_info(
        self,
        *,
        dashboard_id: typing.Optional[DashboardId] = OMIT,
        hide_dashboard_toolbar: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Update the home dashboard assignment for the current tenant.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        dashboard_id : typing.Optional[DashboardId]
            JSON object with the dashboard Id.

        hide_dashboard_toolbar : typing.Optional[bool]
            Hide dashboard toolbar flag. Useful for rendering dashboards on mobile.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/tenant/dashboard/home/info",
            method="POST",
            json={
                "dashboardId": convert_and_respect_annotation_metadata(
                    object_=dashboard_id, annotation=DashboardId, direction="write"
                ),
                "hideDashboardToolbar": hide_dashboard_toolbar,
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

    async def assign_dashboard_to_edge(
        self, edge_id: str, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Dashboard]:
        """
        Creates assignment of an existing dashboard to an instance of The Edge. Assignment works in async way - first, notification event pushed to edge service queue on platform. Second, remote edge service will receive a copy of assignment dashboard (Edge will receive this instantly, if it's currently connected, or once it's going to be connected to platform). Third, once dashboard will be delivered to edge service, it's going to be available for usage on remote edge instance.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        edge_id : str

        dashboard_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Dashboard]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/edge/{encode_path_param(edge_id)}/dashboard/{encode_path_param(dashboard_id)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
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

    async def unassign_dashboard_from_edge(
        self, edge_id: str, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Dashboard]:
        """
        Clears assignment of the dashboard to the edge. Unassignment works in async way - first, 'unassign' notification event pushed to edge queue on platform. Second, remote edge service will receive an 'unassign' command to remove dashboard (Edge will receive this instantly, if it's currently connected, or once it's going to be connected to platform). Third, once 'unassign' command will be delivered to edge service, it's going to remove dashboard locally.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        edge_id : str

        dashboard_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Dashboard]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/edge/{encode_path_param(edge_id)}/dashboard/{encode_path_param(dashboard_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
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

    async def save_dashboard(
        self,
        *,
        title: str,
        accept_encoding: typing.Optional[str] = None,
        image: typing.Optional[str] = OMIT,
        mobile_hide: typing.Optional[bool] = OMIT,
        mobile_order: typing.Optional[int] = OMIT,
        configuration: typing.Optional[JsonNode] = OMIT,
        name: typing.Optional[str] = OMIT,
        resources: typing.Optional[typing.Sequence[ResourceExportData]] = OMIT,
        id: typing.Optional[DashboardId] = OMIT,
        created_time: typing.Optional[int] = OMIT,
        tenant_id: typing.Optional[TenantId] = OMIT,
        assigned_customers: typing.Optional[typing.Sequence[ShortCustomerInfo]] = OMIT,
        version: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Create or update the Dashboard. When creating dashboard, platform generates Dashboard Id as [time-based UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier#Version_1_(date-time_and_MAC_address)). The newly created Dashboard id will be present in the response. Specify existing Dashboard id to update the dashboard. Referencing non-existing dashboard Id will cause 'Not Found' error. Remove 'id', 'tenantId' and optionally 'customerId' from the request body example (below) to create new Dashboard entity.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        title : str
            Title of the dashboard.

        accept_encoding : typing.Optional[str]

        image : typing.Optional[str]
            Thumbnail picture for rendering of the dashboards in a grid view on mobile devices.

        mobile_hide : typing.Optional[bool]
            Hide dashboard from mobile devices. Useful if the dashboard is not designed for small screens.

        mobile_order : typing.Optional[int]
            Order on mobile devices. Useful to adjust sorting of the dashboards for mobile applications

        configuration : typing.Optional[JsonNode]
            JSON object with main configuration of the dashboard: layouts, widgets, aliases, etc. The JSON structure of the dashboard configuration is quite complex. The easiest way to learn it is to export existing dashboard to JSON.

        name : typing.Optional[str]
            Same as title of the dashboard. Read-only field. Update the 'title' to change the 'name' of the dashboard.

        resources : typing.Optional[typing.Sequence[ResourceExportData]]

        id : typing.Optional[DashboardId]
            JSON object with the dashboard Id. Specify existing dashboard Id to update the dashboard. Referencing non-existing dashboard id will cause error. Omit this field to create new dashboard.

        created_time : typing.Optional[int]
            Timestamp of the dashboard creation, in milliseconds

        tenant_id : typing.Optional[TenantId]
            JSON object with Tenant Id. Tenant Id of the dashboard can't be changed.

        assigned_customers : typing.Optional[typing.Sequence[ShortCustomerInfo]]
            List of assigned customers with their info.

        version : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/dashboard",
            method="POST",
            json={
                "title": title,
                "image": image,
                "mobileHide": mobile_hide,
                "mobileOrder": mobile_order,
                "configuration": configuration,
                "name": name,
                "resources": convert_and_respect_annotation_metadata(
                    object_=resources, annotation=typing.Sequence[ResourceExportData], direction="write"
                ),
                "id": convert_and_respect_annotation_metadata(object_=id, annotation=DashboardId, direction="write"),
                "createdTime": created_time,
                "tenantId": convert_and_respect_annotation_metadata(
                    object_=tenant_id, annotation=TenantId, direction="write"
                ),
                "assignedCustomers": convert_and_respect_annotation_metadata(
                    object_=assigned_customers, annotation=typing.Sequence[ShortCustomerInfo], direction="write"
                ),
                "version": version,
            },
            headers={
                "content-type": "application/json",
                "Accept-Encoding": str(accept_encoding) if accept_encoding is not None else None,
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

    async def update_dashboard_customers(
        self,
        dashboard_id: str,
        *,
        request: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Dashboard]:
        """
        Updates the list of Customers that this Dashboard is assigned to. Removes previous assignments to customers that are not in the provided list. Returns the Dashboard object.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        dashboard_id : str
            A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Dashboard]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/dashboard/{encode_path_param(dashboard_id)}/customers",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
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

    async def remove_dashboard_customers(
        self,
        dashboard_id: str,
        *,
        request: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Dashboard]:
        """
        Removes the list of Customers from the existing list of assignments for the Dashboard. Keeps other assignments to customers that are not in the provided list. Returns the Dashboard object.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        dashboard_id : str
            A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Dashboard]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/dashboard/{encode_path_param(dashboard_id)}/customers/remove",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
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

    async def add_dashboard_customers(
        self,
        dashboard_id: str,
        *,
        request: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Dashboard]:
        """
        Adds the list of Customers to the existing list of assignments for the Dashboard. Keeps previous assignments to customers that are not in the provided list. Returns the Dashboard object.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        dashboard_id : str
            A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Dashboard]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/dashboard/{encode_path_param(dashboard_id)}/customers/add",
            method="POST",
            json=request,
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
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

    async def assign_dashboard_to_customer(
        self, customer_id: str, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Dashboard]:
        """
        Assign the Dashboard to specified Customer or do nothing if the Dashboard is already assigned to that Customer. Returns the Dashboard object.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        customer_id : str
            A string value representing the customer id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        dashboard_id : str
            A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Dashboard]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/customer/{encode_path_param(customer_id)}/dashboard/{encode_path_param(dashboard_id)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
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

    async def unassign_dashboard_from_customer(
        self, customer_id: str, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Dashboard]:
        """
        Unassign the Dashboard from specified Customer or do nothing if the Dashboard is already assigned to that Customer. Returns the Dashboard object.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        customer_id : str
            A string value representing the customer id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        dashboard_id : str
            A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Dashboard]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/customer/{encode_path_param(customer_id)}/dashboard/{encode_path_param(dashboard_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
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

    async def assign_dashboard_to_public_customer(
        self, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Dashboard]:
        """
        Assigns the dashboard to a special, auto-generated 'Public' Customer. Once assigned, unauthenticated users may browse the dashboard. This method is useful if you like to embed the dashboard on public web pages to be available for users that are not logged in. Be aware that making the dashboard public does not mean that it automatically makes all devices and assets you use in the dashboard to be public.Use [assign Asset to Public Customer](#!/asset-controller/assignAssetToPublicCustomerUsingPOST) and [assign Device to Public Customer](#!/device-controller/assignDeviceToPublicCustomerUsingPOST) for this purpose. Returns the Dashboard object.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        dashboard_id : str
            A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Dashboard]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/customer/public/dashboard/{encode_path_param(dashboard_id)}",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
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

    async def unassign_dashboard_from_public_customer(
        self, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Dashboard]:
        """
        Unassigns the dashboard from a special, auto-generated 'Public' Customer. Once unassigned, unauthenticated users may no longer browse the dashboard. Returns the Dashboard object.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        dashboard_id : str
            A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Dashboard]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/customer/public/dashboard/{encode_path_param(dashboard_id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dashboard,
                    parse_obj_as(
                        type_=Dashboard,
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

    async def get_tenant_dashboards(
        self,
        tenant_id: str,
        *,
        page_size: int,
        page: int,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetTenantDashboardsRequestSortProperty] = None,
        sort_order: typing.Optional[GetTenantDashboardsRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PageDataDashboardInfo]:
        """
        Returns a page of dashboard info objects owned by tenant. The Dashboard Info object contains lightweight information about the dashboard (e.g. title, image, assigned customers) but does not contain the heavyweight configuration JSON. You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details.

        Available for users with 'SYS_ADMIN' authority.

        Parameters
        ----------
        tenant_id : str
            A string value representing the tenant id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the dashboard title.

        sort_property : typing.Optional[GetTenantDashboardsRequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetTenantDashboardsRequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PageDataDashboardInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/tenant/{encode_path_param(tenant_id)}/dashboards",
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
                    PageDataDashboardInfo,
                    parse_obj_as(
                        type_=PageDataDashboardInfo,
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

    async def get_tenant_dashboards1(
        self,
        *,
        page_size: int,
        page: int,
        mobile: typing.Optional[bool] = None,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetTenantDashboards1RequestSortProperty] = None,
        sort_order: typing.Optional[GetTenantDashboards1RequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PageDataDashboardInfo]:
        """
        Returns a page of dashboard info objects owned by the tenant of a current user. The Dashboard Info object contains lightweight information about the dashboard (e.g. title, image, assigned customers) but does not contain the heavyweight configuration JSON. You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        mobile : typing.Optional[bool]
            Exclude dashboards that are hidden for mobile

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the dashboard title.

        sort_property : typing.Optional[GetTenantDashboards1RequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetTenantDashboards1RequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PageDataDashboardInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/tenant/dashboards",
            method="GET",
            params={
                "pageSize": page_size,
                "page": page,
                "mobile": mobile,
                "textSearch": text_search,
                "sortProperty": sort_property,
                "sortOrder": sort_order,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PageDataDashboardInfo,
                    parse_obj_as(
                        type_=PageDataDashboardInfo,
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

    async def get_edge_dashboards(
        self,
        edge_id: str,
        *,
        page_size: int,
        page: int,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetEdgeDashboardsRequestSortProperty] = None,
        sort_order: typing.Optional[GetEdgeDashboardsRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PageDataDashboardInfo]:
        """
        Returns a page of dashboard info objects assigned to the specified edge. The Dashboard Info object contains lightweight information about the dashboard (e.g. title, image, assigned customers) but does not contain the heavyweight configuration JSON. You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details.

        Available for users with 'TENANT_ADMIN' or 'CUSTOMER_USER' authority.

        Parameters
        ----------
        edge_id : str
            A string value representing the edge id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the dashboard title.

        sort_property : typing.Optional[GetEdgeDashboardsRequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetEdgeDashboardsRequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PageDataDashboardInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/edge/{encode_path_param(edge_id)}/dashboards",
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
                    PageDataDashboardInfo,
                    parse_obj_as(
                        type_=PageDataDashboardInfo,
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

    async def get_dashboards_by_ids(
        self,
        *,
        dashboard_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[DashboardInfo]]:
        """
        Returns a list of DashboardInfo objects based on the provided ids.

        Available for users with 'TENANT_ADMIN' or 'CUSTOMER_USER' authority.

        Parameters
        ----------
        dashboard_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of dashboard ids, separated by comma ','

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[DashboardInfo]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/dashboards",
            method="GET",
            params={
                "dashboardIds": dashboard_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[DashboardInfo],
                    parse_obj_as(
                        type_=typing.List[DashboardInfo],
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

    async def get_dashboard_by_id(
        self,
        dashboard_id: str,
        *,
        include_resources: typing.Optional[bool] = None,
        accept_encoding: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Get the dashboard based on 'dashboardId' parameter. The Dashboard object is a heavyweight object that contains information about the dashboard (e.g. title, image, assigned customers) and also configuration JSON (e.g. layouts, widgets, entity aliases).

        Available for users with 'TENANT_ADMIN' or 'CUSTOMER_USER' authority.

        Parameters
        ----------
        dashboard_id : str
            A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        include_resources : typing.Optional[bool]
            Export used resources and replace resource links with resource metadata

        accept_encoding : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/dashboard/{encode_path_param(dashboard_id)}",
            method="GET",
            params={
                "includeResources": include_resources,
            },
            headers={
                "Accept-Encoding": str(accept_encoding) if accept_encoding is not None else None,
            },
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

    async def delete_dashboard(
        self, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete the Dashboard.

        Available for users with 'TENANT_ADMIN' authority.

        Parameters
        ----------
        dashboard_id : str
            A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/dashboard/{encode_path_param(dashboard_id)}",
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

    async def get_server_time(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Get the server time (milliseconds since January 1, 1970 UTC). Used to adjust view of the dashboards according to the difference between browser and server time.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/dashboard/serverTime",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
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

    async def get_max_datapoints_limit(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.Any]:
        """
        Get the maximum number of data points that dashboard may request from the server per in a single subscription command. This value impacts the time window behavior. It impacts 'Max values' parameter in case user selects 'None' as 'Data aggregation function'. It also impacts the 'Grouping interval' in case of any other 'Data aggregation function' is selected. The actual value of the limit is configurable in the system configuration file.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Any]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/dashboard/maxDatapointsLimit",
            method="GET",
            request_options=request_options,
        )
        try:
            if _response is None or not _response.text.strip():
                return AsyncHttpResponse(response=_response, data=None)
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Any,
                    parse_obj_as(
                        type_=typing.Any,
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

    async def get_dashboard_info_by_id(
        self, dashboard_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DashboardInfo]:
        """
        Get the information about the dashboard based on 'dashboardId' parameter. The Dashboard Info object contains lightweight information about the dashboard (e.g. title, image, assigned customers) but does not contain the heavyweight configuration JSON.

        Parameters
        ----------
        dashboard_id : str
            A string value representing the dashboard id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DashboardInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/dashboard/info/{encode_path_param(dashboard_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DashboardInfo,
                    parse_obj_as(
                        type_=DashboardInfo,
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

    async def get_home_dashboard(
        self, *, accept_encoding: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Returns the home dashboard object that is configured as 'homeDashboardId' parameter in the 'additionalInfo' of the User. If 'homeDashboardId' parameter is not set on the User level and the User has authority 'CUSTOMER_USER', check the same parameter for the corresponding Customer. If 'homeDashboardId' parameter is not set on the User and Customer levels then checks the same parameter for the Tenant that owns the user. The Dashboard object is a heavyweight object that contains information about the dashboard (e.g. title, image, assigned customers) and also configuration JSON (e.g. layouts, widgets, entity aliases).

        Available for users with 'TENANT_ADMIN' or 'CUSTOMER_USER' authority.

        Parameters
        ----------
        accept_encoding : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/dashboard/home",
            method="GET",
            headers={
                "Accept-Encoding": str(accept_encoding) if accept_encoding is not None else None,
            },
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

    async def get_home_dashboard_info(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[HomeDashboardInfo]:
        """
        Returns the home dashboard info object that is configured as 'homeDashboardId' parameter in the 'additionalInfo' of the User. If 'homeDashboardId' parameter is not set on the User level and the User has authority 'CUSTOMER_USER', check the same parameter for the corresponding Customer. If 'homeDashboardId' parameter is not set on the User and Customer levels then checks the same parameter for the Tenant that owns the user.

        Available for users with 'TENANT_ADMIN' or 'CUSTOMER_USER' authority.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[HomeDashboardInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/dashboard/home/info",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    HomeDashboardInfo,
                    parse_obj_as(
                        type_=HomeDashboardInfo,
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

    async def get_customer_dashboards(
        self,
        customer_id: str,
        *,
        page_size: int,
        page: int,
        mobile: typing.Optional[bool] = None,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetCustomerDashboardsRequestSortProperty] = None,
        sort_order: typing.Optional[GetCustomerDashboardsRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PageDataDashboardInfo]:
        """
        Returns a page of dashboard info objects owned by the specified customer. The Dashboard Info object contains lightweight information about the dashboard (e.g. title, image, assigned customers) but does not contain the heavyweight configuration JSON. You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details.

        Available for users with 'TENANT_ADMIN' or 'CUSTOMER_USER' authority.

        Parameters
        ----------
        customer_id : str
            A string value representing the customer id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        mobile : typing.Optional[bool]
            Exclude dashboards that are hidden for mobile

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the dashboard title.

        sort_property : typing.Optional[GetCustomerDashboardsRequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetCustomerDashboardsRequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PageDataDashboardInfo]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/customer/{encode_path_param(customer_id)}/dashboards",
            method="GET",
            params={
                "pageSize": page_size,
                "page": page,
                "mobile": mobile,
                "textSearch": text_search,
                "sortProperty": sort_property,
                "sortOrder": sort_order,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PageDataDashboardInfo,
                    parse_obj_as(
                        type_=PageDataDashboardInfo,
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
