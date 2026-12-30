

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
from ..types.check_access_response import CheckAccessResponse
from ..types.debug_options import DebugOptions
from ..types.g_suite_principal import GSuitePrincipal
from ..types.list_item_names_for_unmapped_identity_response import ListItemNamesForUnmappedIdentityResponse
from ..types.list_unmapped_identities_response import ListUnmappedIdentitiesResponse
from ..types.search_items_by_view_url_response import SearchItemsByViewUrlResponse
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
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDebugClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> HttpResponse[SearchItemsByViewUrlResponse]:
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
        HttpResponse[SearchItemsByViewUrlResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/debug/{encode_path_param(name)}/items:searchByViewUrl",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "debugOptions": convert_and_respect_annotation_metadata(
                    object_=debug_options, annotation=DebugOptions, direction="write"
                ),
                "pageToken": page_token,
                "viewUrl": view_url,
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
                    SearchItemsByViewUrlResponse,
                    parse_obj_as(
                        type_=SearchItemsByViewUrlResponse,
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
    ) -> HttpResponse[CheckAccessResponse]:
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
        HttpResponse[CheckAccessResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/debug/{encode_path_param(name)}:checkAccess",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "debugOptions.enableDebugging": debug_options_enable_debugging,
            },
            json={
                "groupResourceName": group_resource_name,
                "gsuitePrincipal": convert_and_respect_annotation_metadata(
                    object_=gsuite_principal, annotation=GSuitePrincipal, direction="write"
                ),
                "userResourceName": user_resource_name,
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
                    CheckAccessResponse,
                    parse_obj_as(
                        type_=CheckAccessResponse,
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
    ) -> HttpResponse[ListItemNamesForUnmappedIdentityResponse]:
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
        HttpResponse[ListItemNamesForUnmappedIdentityResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/debug/{encode_path_param(parent)}/items:forunmappedidentity",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "debugOptions.enableDebugging": debug_options_enable_debugging,
                "groupResourceName": group_resource_name,
                "pageSize": page_size,
                "pageToken": page_token,
                "userResourceName": user_resource_name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListItemNamesForUnmappedIdentityResponse,
                    parse_obj_as(
                        type_=ListItemNamesForUnmappedIdentityResponse,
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
    ) -> HttpResponse[ListUnmappedIdentitiesResponse]:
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
        HttpResponse[ListUnmappedIdentitiesResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/debug/{encode_path_param(parent)}/unmappedids",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "debugOptions.enableDebugging": debug_options_enable_debugging,
                "pageSize": page_size,
                "pageToken": page_token,
                "resolutionStatusCode": resolution_status_code,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListUnmappedIdentitiesResponse,
                    parse_obj_as(
                        type_=ListUnmappedIdentitiesResponse,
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


class AsyncRawDebugClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> AsyncHttpResponse[SearchItemsByViewUrlResponse]:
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
        AsyncHttpResponse[SearchItemsByViewUrlResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/debug/{encode_path_param(name)}/items:searchByViewUrl",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
            },
            json={
                "debugOptions": convert_and_respect_annotation_metadata(
                    object_=debug_options, annotation=DebugOptions, direction="write"
                ),
                "pageToken": page_token,
                "viewUrl": view_url,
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
                    SearchItemsByViewUrlResponse,
                    parse_obj_as(
                        type_=SearchItemsByViewUrlResponse,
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
    ) -> AsyncHttpResponse[CheckAccessResponse]:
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
        AsyncHttpResponse[CheckAccessResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/debug/{encode_path_param(name)}:checkAccess",
            method="POST",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "debugOptions.enableDebugging": debug_options_enable_debugging,
            },
            json={
                "groupResourceName": group_resource_name,
                "gsuitePrincipal": convert_and_respect_annotation_metadata(
                    object_=gsuite_principal, annotation=GSuitePrincipal, direction="write"
                ),
                "userResourceName": user_resource_name,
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
                    CheckAccessResponse,
                    parse_obj_as(
                        type_=CheckAccessResponse,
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
    ) -> AsyncHttpResponse[ListItemNamesForUnmappedIdentityResponse]:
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
        AsyncHttpResponse[ListItemNamesForUnmappedIdentityResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/debug/{encode_path_param(parent)}/items:forunmappedidentity",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "debugOptions.enableDebugging": debug_options_enable_debugging,
                "groupResourceName": group_resource_name,
                "pageSize": page_size,
                "pageToken": page_token,
                "userResourceName": user_resource_name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListItemNamesForUnmappedIdentityResponse,
                    parse_obj_as(
                        type_=ListItemNamesForUnmappedIdentityResponse,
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
    ) -> AsyncHttpResponse[ListUnmappedIdentitiesResponse]:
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
        AsyncHttpResponse[ListUnmappedIdentitiesResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/debug/{encode_path_param(parent)}/unmappedids",
            method="GET",
            params={
                "$.xgafv": xgafv,
                "access_token": access_token,
                "alt": alt,
                "callback": callback,
                "fields": fields,
                "key": key,
                "oauth_token": oauth_token,
                "prettyPrint": pretty_print,
                "quotaUser": quota_user,
                "upload_protocol": upload_protocol,
                "uploadType": upload_type,
                "debugOptions.enableDebugging": debug_options_enable_debugging,
                "pageSize": page_size,
                "pageToken": page_token,
                "resolutionStatusCode": resolution_status_code,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListUnmappedIdentitiesResponse,
                    parse_obj_as(
                        type_=ListUnmappedIdentitiesResponse,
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
