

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
from ..types.tenant_id import TenantId
from ..types.widgets_bundle import WidgetsBundle
from ..types.widgets_bundle_id import WidgetsBundleId
from .types.get_widgets_bundles_request_sort_order import GetWidgetsBundlesRequestSortOrder
from .types.get_widgets_bundles_request_sort_property import GetWidgetsBundlesRequestSortProperty
from .types.get_widgets_bundles_response import GetWidgetsBundlesResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawWidgetsBundleControllerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def save_widgets_bundle(
        self,
        *,
        id: typing.Optional[WidgetsBundleId] = OMIT,
        created_time: typing.Optional[int] = OMIT,
        tenant_id: typing.Optional[TenantId] = OMIT,
        alias: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        image: typing.Optional[str] = OMIT,
        scada: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        order: typing.Optional[int] = OMIT,
        version: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[WidgetsBundle]:
        """
        Create or update the Widget Bundle. Widget Bundle represents a group(bundle) of widgets. Widgets are grouped into bundle by type or use case.  When creating the bundle, platform generates Widget Bundle Id as [time-based UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier#Version_1_(date-time_and_MAC_address)). The newly created Widget Bundle Id will be present in the response. Specify existing Widget Bundle id to update the Widget Bundle. Referencing non-existing Widget Bundle Id will cause 'Not Found' error.

        Widget Bundle alias is unique in the scope of tenant. Special Tenant Id '13814000-1dd2-11b2-8080-808080808080' is automatically used if the create bundle request is sent by user with 'SYS_ADMIN' authority.Remove 'id', 'tenantId' from the request body example (below) to create new Widgets Bundle entity.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        id : typing.Optional[WidgetsBundleId]
            JSON object with the Widget Bundle Id. Specify this field to update the Widget Bundle. Referencing non-existing Widget Bundle Id will cause error. Omit this field to create new Widget Bundle.

        created_time : typing.Optional[int]
            Timestamp of the Widget Bundle creation, in milliseconds

        tenant_id : typing.Optional[TenantId]
            JSON object with Tenant Id.

        alias : typing.Optional[str]
            Unique alias that is used in widget types as a reference widget bundle

        title : typing.Optional[str]
            Title used in search and UI

        image : typing.Optional[str]
            Relative or external image URL. Replaced with image data URL (Base64) in case of relative URL and 'inlineImages' option enabled.

        scada : typing.Optional[bool]
            Whether widgets bundle contains SCADA symbol widget types.

        description : typing.Optional[str]
            Description

        order : typing.Optional[int]
            Order

        version : typing.Optional[int]

        name : typing.Optional[str]
            Same as title of the Widget Bundle. Read-only field. Update the 'title' to change the 'name' of the Widget Bundle.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[WidgetsBundle]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/widgetsBundle",
            method="POST",
            json={
                "id": convert_and_respect_annotation_metadata(
                    object_=id, annotation=WidgetsBundleId, direction="write"
                ),
                "createdTime": created_time,
                "tenantId": convert_and_respect_annotation_metadata(
                    object_=tenant_id, annotation=TenantId, direction="write"
                ),
                "alias": alias,
                "title": title,
                "image": image,
                "scada": scada,
                "description": description,
                "order": order,
                "version": version,
                "name": name,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WidgetsBundle,
                    parse_obj_as(
                        type_=WidgetsBundle,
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

    def update_widgets_bundle_widget_types(
        self,
        widgets_bundle_id: str,
        *,
        request: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Updates widgets bundle widgets list.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        widgets_bundle_id : str
            A string value representing the widget bundle id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/widgetsBundle/{encode_path_param(widgets_bundle_id)}/widgetTypes",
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
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_widgets_bundle_widget_fqns(
        self,
        widgets_bundle_id: str,
        *,
        request: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Updates widgets bundle widgets list from widget type FQNs list.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        widgets_bundle_id : str
            A string value representing the widget bundle id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/widgetsBundle/{encode_path_param(widgets_bundle_id)}/widgetTypeFqns",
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
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_widgets_bundles(
        self,
        *,
        page_size: int,
        page: int,
        widgets_bundle_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetWidgetsBundlesRequestSortProperty] = None,
        sort_order: typing.Optional[GetWidgetsBundlesRequestSortOrder] = None,
        tenant_only: typing.Optional[bool] = None,
        full_search: typing.Optional[bool] = None,
        scada_first: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetWidgetsBundlesResponse]:
        """
        Returns a page of Widget Bundle objects available for current user. Widget Bundle represents a group(bundle) of widgets. Widgets are grouped into bundle by type or use case.  You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details.

        Available for any authorized user.

        Parameters
        ----------
        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        widgets_bundle_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of widgets bundle ids, separated by comma ','

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the widget bundle title.

        sort_property : typing.Optional[GetWidgetsBundlesRequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetWidgetsBundlesRequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        tenant_only : typing.Optional[bool]
            Optional boolean parameter to include only tenant-level bundles without system

        full_search : typing.Optional[bool]
            Optional boolean parameter indicating extended search of widget bundles by description and by name / description of related widget types

        scada_first : typing.Optional[bool]
            Optional boolean parameter indicating whether to fetch widgets bundles with SCADA symbols first. Works only when fullSearch parameter is enabled

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetWidgetsBundlesResponse]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/widgetsBundles",
            method="GET",
            params={
                "widgetsBundleIds": widgets_bundle_ids,
                "pageSize": page_size,
                "page": page,
                "textSearch": text_search,
                "sortProperty": sort_property,
                "sortOrder": sort_order,
                "tenantOnly": tenant_only,
                "fullSearch": full_search,
                "scadaFirst": scada_first,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetWidgetsBundlesResponse,
                    parse_obj_as(
                        type_=GetWidgetsBundlesResponse,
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

    def get_widgets_bundle_by_id(
        self,
        widgets_bundle_id: str,
        *,
        inline_images: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[WidgetsBundle]:
        """
        Get the Widget Bundle based on the provided Widget Bundle Id. Widget Bundle represents a group(bundle) of widgets. Widgets are grouped into bundle by type or use case.

        Available for any authorized user.

        Parameters
        ----------
        widgets_bundle_id : str
            A string value representing the widget bundle id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        inline_images : typing.Optional[bool]
            Inline images as a data URL (Base64)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[WidgetsBundle]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/widgetsBundle/{encode_path_param(widgets_bundle_id)}",
            method="GET",
            params={
                "inlineImages": inline_images,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WidgetsBundle,
                    parse_obj_as(
                        type_=WidgetsBundle,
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

    def delete_widgets_bundle(
        self, widgets_bundle_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Deletes the widget bundle. Referencing non-existing Widget Bundle Id will cause an error.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        widgets_bundle_id : str
            A string value representing the widget bundle id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/widgetsBundle/{encode_path_param(widgets_bundle_id)}",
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


class AsyncRawWidgetsBundleControllerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def save_widgets_bundle(
        self,
        *,
        id: typing.Optional[WidgetsBundleId] = OMIT,
        created_time: typing.Optional[int] = OMIT,
        tenant_id: typing.Optional[TenantId] = OMIT,
        alias: typing.Optional[str] = OMIT,
        title: typing.Optional[str] = OMIT,
        image: typing.Optional[str] = OMIT,
        scada: typing.Optional[bool] = OMIT,
        description: typing.Optional[str] = OMIT,
        order: typing.Optional[int] = OMIT,
        version: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[WidgetsBundle]:
        """
        Create or update the Widget Bundle. Widget Bundle represents a group(bundle) of widgets. Widgets are grouped into bundle by type or use case.  When creating the bundle, platform generates Widget Bundle Id as [time-based UUID](https://en.wikipedia.org/wiki/Universally_unique_identifier#Version_1_(date-time_and_MAC_address)). The newly created Widget Bundle Id will be present in the response. Specify existing Widget Bundle id to update the Widget Bundle. Referencing non-existing Widget Bundle Id will cause 'Not Found' error.

        Widget Bundle alias is unique in the scope of tenant. Special Tenant Id '13814000-1dd2-11b2-8080-808080808080' is automatically used if the create bundle request is sent by user with 'SYS_ADMIN' authority.Remove 'id', 'tenantId' from the request body example (below) to create new Widgets Bundle entity.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        id : typing.Optional[WidgetsBundleId]
            JSON object with the Widget Bundle Id. Specify this field to update the Widget Bundle. Referencing non-existing Widget Bundle Id will cause error. Omit this field to create new Widget Bundle.

        created_time : typing.Optional[int]
            Timestamp of the Widget Bundle creation, in milliseconds

        tenant_id : typing.Optional[TenantId]
            JSON object with Tenant Id.

        alias : typing.Optional[str]
            Unique alias that is used in widget types as a reference widget bundle

        title : typing.Optional[str]
            Title used in search and UI

        image : typing.Optional[str]
            Relative or external image URL. Replaced with image data URL (Base64) in case of relative URL and 'inlineImages' option enabled.

        scada : typing.Optional[bool]
            Whether widgets bundle contains SCADA symbol widget types.

        description : typing.Optional[str]
            Description

        order : typing.Optional[int]
            Order

        version : typing.Optional[int]

        name : typing.Optional[str]
            Same as title of the Widget Bundle. Read-only field. Update the 'title' to change the 'name' of the Widget Bundle.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[WidgetsBundle]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/widgetsBundle",
            method="POST",
            json={
                "id": convert_and_respect_annotation_metadata(
                    object_=id, annotation=WidgetsBundleId, direction="write"
                ),
                "createdTime": created_time,
                "tenantId": convert_and_respect_annotation_metadata(
                    object_=tenant_id, annotation=TenantId, direction="write"
                ),
                "alias": alias,
                "title": title,
                "image": image,
                "scada": scada,
                "description": description,
                "order": order,
                "version": version,
                "name": name,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WidgetsBundle,
                    parse_obj_as(
                        type_=WidgetsBundle,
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

    async def update_widgets_bundle_widget_types(
        self,
        widgets_bundle_id: str,
        *,
        request: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Updates widgets bundle widgets list.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        widgets_bundle_id : str
            A string value representing the widget bundle id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/widgetsBundle/{encode_path_param(widgets_bundle_id)}/widgetTypes",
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
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_widgets_bundle_widget_fqns(
        self,
        widgets_bundle_id: str,
        *,
        request: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Updates widgets bundle widgets list from widget type FQNs list.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        widgets_bundle_id : str
            A string value representing the widget bundle id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/widgetsBundle/{encode_path_param(widgets_bundle_id)}/widgetTypeFqns",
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
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_widgets_bundles(
        self,
        *,
        page_size: int,
        page: int,
        widgets_bundle_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        text_search: typing.Optional[str] = None,
        sort_property: typing.Optional[GetWidgetsBundlesRequestSortProperty] = None,
        sort_order: typing.Optional[GetWidgetsBundlesRequestSortOrder] = None,
        tenant_only: typing.Optional[bool] = None,
        full_search: typing.Optional[bool] = None,
        scada_first: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetWidgetsBundlesResponse]:
        """
        Returns a page of Widget Bundle objects available for current user. Widget Bundle represents a group(bundle) of widgets. Widgets are grouped into bundle by type or use case.  You can specify parameters to filter the results. The result is wrapped with PageData object that allows you to iterate over result set using pagination. See response schema for more details.

        Available for any authorized user.

        Parameters
        ----------
        page_size : int
            Maximum amount of entities in a one page

        page : int
            Sequence number of page starting from 0

        widgets_bundle_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A list of widgets bundle ids, separated by comma ','

        text_search : typing.Optional[str]
            The case insensitive 'substring' filter based on the widget bundle title.

        sort_property : typing.Optional[GetWidgetsBundlesRequestSortProperty]
            Property of entity to sort by

        sort_order : typing.Optional[GetWidgetsBundlesRequestSortOrder]
            Sort order. ASC (ASCENDING) or DESC (DESCENDING)

        tenant_only : typing.Optional[bool]
            Optional boolean parameter to include only tenant-level bundles without system

        full_search : typing.Optional[bool]
            Optional boolean parameter indicating extended search of widget bundles by description and by name / description of related widget types

        scada_first : typing.Optional[bool]
            Optional boolean parameter indicating whether to fetch widgets bundles with SCADA symbols first. Works only when fullSearch parameter is enabled

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetWidgetsBundlesResponse]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/widgetsBundles",
            method="GET",
            params={
                "widgetsBundleIds": widgets_bundle_ids,
                "pageSize": page_size,
                "page": page,
                "textSearch": text_search,
                "sortProperty": sort_property,
                "sortOrder": sort_order,
                "tenantOnly": tenant_only,
                "fullSearch": full_search,
                "scadaFirst": scada_first,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetWidgetsBundlesResponse,
                    parse_obj_as(
                        type_=GetWidgetsBundlesResponse,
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

    async def get_widgets_bundle_by_id(
        self,
        widgets_bundle_id: str,
        *,
        inline_images: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[WidgetsBundle]:
        """
        Get the Widget Bundle based on the provided Widget Bundle Id. Widget Bundle represents a group(bundle) of widgets. Widgets are grouped into bundle by type or use case.

        Available for any authorized user.

        Parameters
        ----------
        widgets_bundle_id : str
            A string value representing the widget bundle id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        inline_images : typing.Optional[bool]
            Inline images as a data URL (Base64)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[WidgetsBundle]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/widgetsBundle/{encode_path_param(widgets_bundle_id)}",
            method="GET",
            params={
                "inlineImages": inline_images,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WidgetsBundle,
                    parse_obj_as(
                        type_=WidgetsBundle,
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

    async def delete_widgets_bundle(
        self, widgets_bundle_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Deletes the widget bundle. Referencing non-existing Widget Bundle Id will cause an error.

        Available for users with 'SYS_ADMIN' or 'TENANT_ADMIN' authority.

        Parameters
        ----------
        widgets_bundle_id : str
            A string value representing the widget bundle id. For example, '784f394c-42b6-435a-983c-b7beff2784f9'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/widgetsBundle/{encode_path_param(widgets_bundle_id)}",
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
