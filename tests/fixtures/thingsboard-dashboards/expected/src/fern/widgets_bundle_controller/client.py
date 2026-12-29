

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.tenant_id import TenantId
from ..types.widgets_bundle import WidgetsBundle
from ..types.widgets_bundle_id import WidgetsBundleId
from .raw_client import AsyncRawWidgetsBundleControllerClient, RawWidgetsBundleControllerClient
from .types.get_widgets_bundles_request_sort_order import GetWidgetsBundlesRequestSortOrder
from .types.get_widgets_bundles_request_sort_property import GetWidgetsBundlesRequestSortProperty
from .types.get_widgets_bundles_response import GetWidgetsBundlesResponse


OMIT = typing.cast(typing.Any, ...)


class WidgetsBundleControllerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWidgetsBundleControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWidgetsBundleControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWidgetsBundleControllerClient
        """
        return self._raw_client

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
    ) -> WidgetsBundle:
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
        WidgetsBundle
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.widgets_bundle_controller.save_widgets_bundle()
        """
        _response = self._raw_client.save_widgets_bundle(
            id=id,
            created_time=created_time,
            tenant_id=tenant_id,
            alias=alias,
            title=title,
            image=image,
            scada=scada,
            description=description,
            order=order,
            version=version,
            name=name,
            request_options=request_options,
        )
        return _response.data

    def update_widgets_bundle_widget_types(
        self,
        widgets_bundle_id: str,
        *,
        request: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.widgets_bundle_controller.update_widgets_bundle_widget_types(
            widgets_bundle_id="widgetsBundleId",
            request=["string"],
        )
        """
        _response = self._raw_client.update_widgets_bundle_widget_types(
            widgets_bundle_id, request=request, request_options=request_options
        )
        return _response.data

    def update_widgets_bundle_widget_fqns(
        self,
        widgets_bundle_id: str,
        *,
        request: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.widgets_bundle_controller.update_widgets_bundle_widget_fqns(
            widgets_bundle_id="widgetsBundleId",
            request=["string"],
        )
        """
        _response = self._raw_client.update_widgets_bundle_widget_fqns(
            widgets_bundle_id, request=request, request_options=request_options
        )
        return _response.data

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
    ) -> GetWidgetsBundlesResponse:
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
        GetWidgetsBundlesResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.widgets_bundle_controller.get_widgets_bundles(
            widgets_bundle_ids=["widgetsBundleIds"],
            page_size=1,
            page=1,
        )
        """
        _response = self._raw_client.get_widgets_bundles(
            page_size=page_size,
            page=page,
            widgets_bundle_ids=widgets_bundle_ids,
            text_search=text_search,
            sort_property=sort_property,
            sort_order=sort_order,
            tenant_only=tenant_only,
            full_search=full_search,
            scada_first=scada_first,
            request_options=request_options,
        )
        return _response.data

    def get_widgets_bundle_by_id(
        self,
        widgets_bundle_id: str,
        *,
        inline_images: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WidgetsBundle:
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
        WidgetsBundle
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.widgets_bundle_controller.get_widgets_bundle_by_id(
            widgets_bundle_id="widgetsBundleId",
        )
        """
        _response = self._raw_client.get_widgets_bundle_by_id(
            widgets_bundle_id, inline_images=inline_images, request_options=request_options
        )
        return _response.data

    def delete_widgets_bundle(
        self, widgets_bundle_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.widgets_bundle_controller.delete_widgets_bundle(
            widgets_bundle_id="widgetsBundleId",
        )
        """
        _response = self._raw_client.delete_widgets_bundle(widgets_bundle_id, request_options=request_options)
        return _response.data


class AsyncWidgetsBundleControllerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWidgetsBundleControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWidgetsBundleControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWidgetsBundleControllerClient
        """
        return self._raw_client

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
    ) -> WidgetsBundle:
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
        WidgetsBundle
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.widgets_bundle_controller.save_widgets_bundle()


        asyncio.run(main())
        """
        _response = await self._raw_client.save_widgets_bundle(
            id=id,
            created_time=created_time,
            tenant_id=tenant_id,
            alias=alias,
            title=title,
            image=image,
            scada=scada,
            description=description,
            order=order,
            version=version,
            name=name,
            request_options=request_options,
        )
        return _response.data

    async def update_widgets_bundle_widget_types(
        self,
        widgets_bundle_id: str,
        *,
        request: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.widgets_bundle_controller.update_widgets_bundle_widget_types(
                widgets_bundle_id="widgetsBundleId",
                request=["string"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_widgets_bundle_widget_types(
            widgets_bundle_id, request=request, request_options=request_options
        )
        return _response.data

    async def update_widgets_bundle_widget_fqns(
        self,
        widgets_bundle_id: str,
        *,
        request: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.widgets_bundle_controller.update_widgets_bundle_widget_fqns(
                widgets_bundle_id="widgetsBundleId",
                request=["string"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_widgets_bundle_widget_fqns(
            widgets_bundle_id, request=request, request_options=request_options
        )
        return _response.data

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
    ) -> GetWidgetsBundlesResponse:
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
        GetWidgetsBundlesResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.widgets_bundle_controller.get_widgets_bundles(
                widgets_bundle_ids=["widgetsBundleIds"],
                page_size=1,
                page=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_widgets_bundles(
            page_size=page_size,
            page=page,
            widgets_bundle_ids=widgets_bundle_ids,
            text_search=text_search,
            sort_property=sort_property,
            sort_order=sort_order,
            tenant_only=tenant_only,
            full_search=full_search,
            scada_first=scada_first,
            request_options=request_options,
        )
        return _response.data

    async def get_widgets_bundle_by_id(
        self,
        widgets_bundle_id: str,
        *,
        inline_images: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WidgetsBundle:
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
        WidgetsBundle
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.widgets_bundle_controller.get_widgets_bundle_by_id(
                widgets_bundle_id="widgetsBundleId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_widgets_bundle_by_id(
            widgets_bundle_id, inline_images=inline_images, request_options=request_options
        )
        return _response.data

    async def delete_widgets_bundle(
        self, widgets_bundle_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.widgets_bundle_controller.delete_widgets_bundle(
                widgets_bundle_id="widgetsBundleId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_widgets_bundle(widgets_bundle_id, request_options=request_options)
        return _response.data
