

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.check_access_response import CheckAccessResponse
from ..types.debug_options import DebugOptions
from ..types.g_suite_principal import GSuitePrincipal
from ..types.list_item_names_for_unmapped_identity_response import ListItemNamesForUnmappedIdentityResponse
from ..types.list_unmapped_identities_response import ListUnmappedIdentitiesResponse
from ..types.search_items_by_view_url_response import SearchItemsByViewUrlResponse
from .raw_client import AsyncRawDebugClient, RawDebugClient
from .types.cloudsearch_debug_datasources_items_check_access_request_alt import (
    CloudsearchDebugDatasourcesItemsCheckAccessRequestAlt,
)
from .types.cloudsearch_debug_datasources_items_check_access_request_xgafv import (
    CloudsearchDebugDatasourcesItemsCheckAccessRequestXgafv,
)
from .types.cloudsearch_debug_datasources_items_search_by_view_url_request_alt import (
    CloudsearchDebugDatasourcesItemsSearchByViewUrlRequestAlt,
)
from .types.cloudsearch_debug_datasources_items_search_by_view_url_request_xgafv import (
    CloudsearchDebugDatasourcesItemsSearchByViewUrlRequestXgafv,
)
from .types.cloudsearch_debug_identitysources_items_list_forunmappedidentity_request_alt import (
    CloudsearchDebugIdentitysourcesItemsListForunmappedidentityRequestAlt,
)
from .types.cloudsearch_debug_identitysources_items_list_forunmappedidentity_request_xgafv import (
    CloudsearchDebugIdentitysourcesItemsListForunmappedidentityRequestXgafv,
)
from .types.cloudsearch_debug_identitysources_unmappedids_list_request_alt import (
    CloudsearchDebugIdentitysourcesUnmappedidsListRequestAlt,
)
from .types.cloudsearch_debug_identitysources_unmappedids_list_request_resolution_status_code import (
    CloudsearchDebugIdentitysourcesUnmappedidsListRequestResolutionStatusCode,
)
from .types.cloudsearch_debug_identitysources_unmappedids_list_request_xgafv import (
    CloudsearchDebugIdentitysourcesUnmappedidsListRequestXgafv,
)


OMIT = typing.cast(typing.Any, ...)


class DebugClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDebugClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDebugClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDebugClient
        """
        return self._raw_client

    def cloudsearch_debug_datasources_items_search_by_view_url(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchDebugDatasourcesItemsSearchByViewUrlRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchDebugDatasourcesItemsSearchByViewUrlRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        debug_options: typing.Optional[DebugOptions] = OMIT,
        page_token: typing.Optional[str] = OMIT,
        view_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SearchItemsByViewUrlResponse:
        """
        Fetches the item whose viewUrl exactly matches that of the URL provided in the request. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        name : str
            Source name, format: datasources/{source_id}

        xgafv : typing.Optional[CloudsearchDebugDatasourcesItemsSearchByViewUrlRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchDebugDatasourcesItemsSearchByViewUrlRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        debug_options : typing.Optional[DebugOptions]
            Common debug options.

        page_token : typing.Optional[str]
            The next_page_token value returned from a previous request, if any.

        view_url : typing.Optional[str]
            Specify the full view URL to find the corresponding item. The maximum length is 2048 characters.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SearchItemsByViewUrlResponse
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.debug.cloudsearch_debug_datasources_items_search_by_view_url(
            name="name",
        )
        """
        _response = self._raw_client.cloudsearch_debug_datasources_items_search_by_view_url(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            debug_options=debug_options,
            page_token=page_token,
            view_url=view_url,
            request_options=request_options,
        )
        return _response.data

    def cloudsearch_debug_datasources_items_check_access(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchDebugDatasourcesItemsCheckAccessRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchDebugDatasourcesItemsCheckAccessRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        debug_options_enable_debugging: typing.Optional[bool] = None,
        group_resource_name: typing.Optional[str] = OMIT,
        gsuite_principal: typing.Optional[GSuitePrincipal] = OMIT,
        user_resource_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CheckAccessResponse:
        """
        Checks whether an item is accessible by specified principal. Principal must be a user; groups and domain values aren't supported. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        name : str
            Item name, format: datasources/{source_id}/items/{item_id}

        xgafv : typing.Optional[CloudsearchDebugDatasourcesItemsCheckAccessRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchDebugDatasourcesItemsCheckAccessRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        debug_options_enable_debugging : typing.Optional[bool]
            If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.

        group_resource_name : typing.Optional[str]
            This principal is a group identified using an external identity. The name field must specify the group resource name with this format: identitysources/{source_id}/groups/{ID}

        gsuite_principal : typing.Optional[GSuitePrincipal]
            This principal is a Google Workspace user, group or domain.

        user_resource_name : typing.Optional[str]
            This principal is a user identified using an external identity. The name field must specify the user resource name with this format: identitysources/{source_id}/users/{ID}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CheckAccessResponse
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.debug.cloudsearch_debug_datasources_items_check_access(
            name="name",
        )
        """
        _response = self._raw_client.cloudsearch_debug_datasources_items_check_access(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            debug_options_enable_debugging=debug_options_enable_debugging,
            group_resource_name=group_resource_name,
            gsuite_principal=gsuite_principal,
            user_resource_name=user_resource_name,
            request_options=request_options,
        )
        return _response.data

    def cloudsearch_debug_identitysources_items_list_forunmappedidentity(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[CloudsearchDebugIdentitysourcesItemsListForunmappedidentityRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchDebugIdentitysourcesItemsListForunmappedidentityRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        debug_options_enable_debugging: typing.Optional[bool] = None,
        group_resource_name: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        user_resource_name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListItemNamesForUnmappedIdentityResponse:
        """
        Lists names of items associated with an unmapped identity. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        parent : str
            The name of the identity source, in the following format: identitysources/{source_id}}

        xgafv : typing.Optional[CloudsearchDebugIdentitysourcesItemsListForunmappedidentityRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchDebugIdentitysourcesItemsListForunmappedidentityRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        debug_options_enable_debugging : typing.Optional[bool]
            If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.

        group_resource_name : typing.Optional[str]

        page_size : typing.Optional[int]
            Maximum number of items to fetch in a request. Defaults to 100.

        page_token : typing.Optional[str]
            The next_page_token value returned from a previous List request, if any.

        user_resource_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListItemNamesForUnmappedIdentityResponse
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.debug.cloudsearch_debug_identitysources_items_list_forunmappedidentity(
            parent="parent",
        )
        """
        _response = self._raw_client.cloudsearch_debug_identitysources_items_list_forunmappedidentity(
            parent,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            debug_options_enable_debugging=debug_options_enable_debugging,
            group_resource_name=group_resource_name,
            page_size=page_size,
            page_token=page_token,
            user_resource_name=user_resource_name,
            request_options=request_options,
        )
        return _response.data

    def cloudsearch_debug_identitysources_unmappedids_list(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[CloudsearchDebugIdentitysourcesUnmappedidsListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchDebugIdentitysourcesUnmappedidsListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        debug_options_enable_debugging: typing.Optional[bool] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        resolution_status_code: typing.Optional[
            CloudsearchDebugIdentitysourcesUnmappedidsListRequestResolutionStatusCode
        ] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListUnmappedIdentitiesResponse:
        """
        Lists unmapped user identities for an identity source. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        parent : str
            The name of the identity source, in the following format: identitysources/{source_id}

        xgafv : typing.Optional[CloudsearchDebugIdentitysourcesUnmappedidsListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchDebugIdentitysourcesUnmappedidsListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        debug_options_enable_debugging : typing.Optional[bool]
            If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.

        page_size : typing.Optional[int]
            Maximum number of items to fetch in a request. Defaults to 100.

        page_token : typing.Optional[str]
            The next_page_token value returned from a previous List request, if any.

        resolution_status_code : typing.Optional[CloudsearchDebugIdentitysourcesUnmappedidsListRequestResolutionStatusCode]
            Limit users selection to this status.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListUnmappedIdentitiesResponse
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.debug.cloudsearch_debug_identitysources_unmappedids_list(
            parent="parent",
        )
        """
        _response = self._raw_client.cloudsearch_debug_identitysources_unmappedids_list(
            parent,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            debug_options_enable_debugging=debug_options_enable_debugging,
            page_size=page_size,
            page_token=page_token,
            resolution_status_code=resolution_status_code,
            request_options=request_options,
        )
        return _response.data


class AsyncDebugClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDebugClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDebugClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDebugClient
        """
        return self._raw_client

    async def cloudsearch_debug_datasources_items_search_by_view_url(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchDebugDatasourcesItemsSearchByViewUrlRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchDebugDatasourcesItemsSearchByViewUrlRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        debug_options: typing.Optional[DebugOptions] = OMIT,
        page_token: typing.Optional[str] = OMIT,
        view_url: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SearchItemsByViewUrlResponse:
        """
        Fetches the item whose viewUrl exactly matches that of the URL provided in the request. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        name : str
            Source name, format: datasources/{source_id}

        xgafv : typing.Optional[CloudsearchDebugDatasourcesItemsSearchByViewUrlRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchDebugDatasourcesItemsSearchByViewUrlRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        debug_options : typing.Optional[DebugOptions]
            Common debug options.

        page_token : typing.Optional[str]
            The next_page_token value returned from a previous request, if any.

        view_url : typing.Optional[str]
            Specify the full view URL to find the corresponding item. The maximum length is 2048 characters.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SearchItemsByViewUrlResponse
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.debug.cloudsearch_debug_datasources_items_search_by_view_url(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_debug_datasources_items_search_by_view_url(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            debug_options=debug_options,
            page_token=page_token,
            view_url=view_url,
            request_options=request_options,
        )
        return _response.data

    async def cloudsearch_debug_datasources_items_check_access(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchDebugDatasourcesItemsCheckAccessRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchDebugDatasourcesItemsCheckAccessRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        debug_options_enable_debugging: typing.Optional[bool] = None,
        group_resource_name: typing.Optional[str] = OMIT,
        gsuite_principal: typing.Optional[GSuitePrincipal] = OMIT,
        user_resource_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CheckAccessResponse:
        """
        Checks whether an item is accessible by specified principal. Principal must be a user; groups and domain values aren't supported. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        name : str
            Item name, format: datasources/{source_id}/items/{item_id}

        xgafv : typing.Optional[CloudsearchDebugDatasourcesItemsCheckAccessRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchDebugDatasourcesItemsCheckAccessRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        debug_options_enable_debugging : typing.Optional[bool]
            If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.

        group_resource_name : typing.Optional[str]
            This principal is a group identified using an external identity. The name field must specify the group resource name with this format: identitysources/{source_id}/groups/{ID}

        gsuite_principal : typing.Optional[GSuitePrincipal]
            This principal is a Google Workspace user, group or domain.

        user_resource_name : typing.Optional[str]
            This principal is a user identified using an external identity. The name field must specify the user resource name with this format: identitysources/{source_id}/users/{ID}

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CheckAccessResponse
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.debug.cloudsearch_debug_datasources_items_check_access(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_debug_datasources_items_check_access(
            name,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            debug_options_enable_debugging=debug_options_enable_debugging,
            group_resource_name=group_resource_name,
            gsuite_principal=gsuite_principal,
            user_resource_name=user_resource_name,
            request_options=request_options,
        )
        return _response.data

    async def cloudsearch_debug_identitysources_items_list_forunmappedidentity(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[CloudsearchDebugIdentitysourcesItemsListForunmappedidentityRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchDebugIdentitysourcesItemsListForunmappedidentityRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        debug_options_enable_debugging: typing.Optional[bool] = None,
        group_resource_name: typing.Optional[str] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        user_resource_name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListItemNamesForUnmappedIdentityResponse:
        """
        Lists names of items associated with an unmapped identity. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        parent : str
            The name of the identity source, in the following format: identitysources/{source_id}}

        xgafv : typing.Optional[CloudsearchDebugIdentitysourcesItemsListForunmappedidentityRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchDebugIdentitysourcesItemsListForunmappedidentityRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        debug_options_enable_debugging : typing.Optional[bool]
            If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.

        group_resource_name : typing.Optional[str]

        page_size : typing.Optional[int]
            Maximum number of items to fetch in a request. Defaults to 100.

        page_token : typing.Optional[str]
            The next_page_token value returned from a previous List request, if any.

        user_resource_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListItemNamesForUnmappedIdentityResponse
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.debug.cloudsearch_debug_identitysources_items_list_forunmappedidentity(
                parent="parent",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_debug_identitysources_items_list_forunmappedidentity(
            parent,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            debug_options_enable_debugging=debug_options_enable_debugging,
            group_resource_name=group_resource_name,
            page_size=page_size,
            page_token=page_token,
            user_resource_name=user_resource_name,
            request_options=request_options,
        )
        return _response.data

    async def cloudsearch_debug_identitysources_unmappedids_list(
        self,
        parent: str,
        *,
        xgafv: typing.Optional[CloudsearchDebugIdentitysourcesUnmappedidsListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchDebugIdentitysourcesUnmappedidsListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        debug_options_enable_debugging: typing.Optional[bool] = None,
        page_size: typing.Optional[int] = None,
        page_token: typing.Optional[str] = None,
        resolution_status_code: typing.Optional[
            CloudsearchDebugIdentitysourcesUnmappedidsListRequestResolutionStatusCode
        ] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListUnmappedIdentitiesResponse:
        """
        Lists unmapped user identities for an identity source. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        parent : str
            The name of the identity source, in the following format: identitysources/{source_id}

        xgafv : typing.Optional[CloudsearchDebugIdentitysourcesUnmappedidsListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchDebugIdentitysourcesUnmappedidsListRequestAlt]
            Data format for response.

        callback : typing.Optional[str]
            JSONP

        fields : typing.Optional[str]
            Selector specifying which fields to include in a partial response.

        key : typing.Optional[str]
            API key. Your API key identifies your project and provides you with API access, quota, and reports. Required unless you provide an OAuth 2.0 token.

        oauth_token : typing.Optional[str]
            OAuth 2.0 token for the current user.

        pretty_print : typing.Optional[bool]
            Returns response with indentations and line breaks.

        quota_user : typing.Optional[str]
            Available to use for quota purposes for server-side applications. Can be any arbitrary string assigned to a user, but should not exceed 40 characters.

        upload_protocol : typing.Optional[str]
            Upload protocol for media (e.g. "raw", "multipart").

        upload_type : typing.Optional[str]
            Legacy upload protocol for media (e.g. "media", "multipart").

        debug_options_enable_debugging : typing.Optional[bool]
            If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.

        page_size : typing.Optional[int]
            Maximum number of items to fetch in a request. Defaults to 100.

        page_token : typing.Optional[str]
            The next_page_token value returned from a previous List request, if any.

        resolution_status_code : typing.Optional[CloudsearchDebugIdentitysourcesUnmappedidsListRequestResolutionStatusCode]
            Limit users selection to this status.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListUnmappedIdentitiesResponse
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.debug.cloudsearch_debug_identitysources_unmappedids_list(
                parent="parent",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_debug_identitysources_unmappedids_list(
            parent,
            xgafv=xgafv,
            access_token=access_token,
            alt=alt,
            callback=callback,
            fields=fields,
            key=key,
            oauth_token=oauth_token,
            pretty_print=pretty_print,
            quota_user=quota_user,
            upload_protocol=upload_protocol,
            upload_type=upload_type,
            debug_options_enable_debugging=debug_options_enable_debugging,
            page_size=page_size,
            page_token=page_token,
            resolution_status_code=resolution_status_code,
            request_options=request_options,
        )
        return _response.data
