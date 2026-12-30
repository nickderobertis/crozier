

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
from ..types.audit_logging_settings import AuditLoggingSettings
from ..types.customer_settings import CustomerSettings
from ..types.data_source_restriction import DataSourceRestriction
from ..types.debug_options import DebugOptions
from ..types.facet_options import FacetOptions
from ..types.g_suite_principal import GSuitePrincipal
from ..types.list_data_source_response import ListDataSourceResponse
from ..types.list_search_applications_response import ListSearchApplicationsResponse
from ..types.operation import Operation
from ..types.query_interpretation_config import QueryInterpretationConfig
from ..types.scoring_config import ScoringConfig
from ..types.search_application import SearchApplication
from ..types.sort_options import SortOptions
from ..types.source_config import SourceConfig
from ..types.vpc_settings import VpcSettings
from .types.cloudsearch_settings_datasources_create_request_alt import CloudsearchSettingsDatasourcesCreateRequestAlt
from .types.cloudsearch_settings_datasources_create_request_xgafv import (
    CloudsearchSettingsDatasourcesCreateRequestXgafv,
)
from .types.cloudsearch_settings_datasources_list_request_alt import CloudsearchSettingsDatasourcesListRequestAlt
from .types.cloudsearch_settings_datasources_list_request_xgafv import CloudsearchSettingsDatasourcesListRequestXgafv
from .types.cloudsearch_settings_get_customer_request_alt import CloudsearchSettingsGetCustomerRequestAlt
from .types.cloudsearch_settings_get_customer_request_xgafv import CloudsearchSettingsGetCustomerRequestXgafv
from .types.cloudsearch_settings_searchapplications_create_request_alt import (
    CloudsearchSettingsSearchapplicationsCreateRequestAlt,
)
from .types.cloudsearch_settings_searchapplications_create_request_xgafv import (
    CloudsearchSettingsSearchapplicationsCreateRequestXgafv,
)
from .types.cloudsearch_settings_searchapplications_delete_request_alt import (
    CloudsearchSettingsSearchapplicationsDeleteRequestAlt,
)
from .types.cloudsearch_settings_searchapplications_delete_request_xgafv import (
    CloudsearchSettingsSearchapplicationsDeleteRequestXgafv,
)
from .types.cloudsearch_settings_searchapplications_get_request_alt import (
    CloudsearchSettingsSearchapplicationsGetRequestAlt,
)
from .types.cloudsearch_settings_searchapplications_get_request_xgafv import (
    CloudsearchSettingsSearchapplicationsGetRequestXgafv,
)
from .types.cloudsearch_settings_searchapplications_list_request_alt import (
    CloudsearchSettingsSearchapplicationsListRequestAlt,
)
from .types.cloudsearch_settings_searchapplications_list_request_xgafv import (
    CloudsearchSettingsSearchapplicationsListRequestXgafv,
)
from .types.cloudsearch_settings_searchapplications_patch_request_alt import (
    CloudsearchSettingsSearchapplicationsPatchRequestAlt,
)
from .types.cloudsearch_settings_searchapplications_patch_request_xgafv import (
    CloudsearchSettingsSearchapplicationsPatchRequestXgafv,
)
from .types.cloudsearch_settings_searchapplications_reset_request_alt import (
    CloudsearchSettingsSearchapplicationsResetRequestAlt,
)
from .types.cloudsearch_settings_searchapplications_reset_request_xgafv import (
    CloudsearchSettingsSearchapplicationsResetRequestXgafv,
)
from .types.cloudsearch_settings_searchapplications_update_request_alt import (
    CloudsearchSettingsSearchapplicationsUpdateRequestAlt,
)
from .types.cloudsearch_settings_searchapplications_update_request_xgafv import (
    CloudsearchSettingsSearchapplicationsUpdateRequestXgafv,
)
from .types.cloudsearch_settings_update_customer_request_alt import CloudsearchSettingsUpdateCustomerRequestAlt
from .types.cloudsearch_settings_update_customer_request_xgafv import CloudsearchSettingsUpdateCustomerRequestXgafv
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def cloudsearch_settings_get_customer(
        self,
        *,
        xgafv: typing.Optional[CloudsearchSettingsGetCustomerRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchSettingsGetCustomerRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CustomerSettings]:
        """
        Get customer settings. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchSettingsGetCustomerRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchSettingsGetCustomerRequestAlt]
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

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CustomerSettings]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/settings/customer",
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
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CustomerSettings,
                    parse_obj_as(
                        type_=CustomerSettings,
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

    def cloudsearch_settings_update_customer(
        self,
        *,
        xgafv: typing.Optional[CloudsearchSettingsUpdateCustomerRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchSettingsUpdateCustomerRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        update_mask: typing.Optional[str] = None,
        audit_logging_settings: typing.Optional[AuditLoggingSettings] = OMIT,
        vpc_settings: typing.Optional[VpcSettings] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Operation]:
        """
        Update customer settings. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchSettingsUpdateCustomerRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchSettingsUpdateCustomerRequestAlt]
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

        update_mask : typing.Optional[str]
            Update mask to control which fields get updated. If you specify a field in the update_mask but don't specify its value here, that field will be cleared. If the mask is not present or empty, all fields will be updated. Currently supported field paths: vpc_settings and audit_logging_settings

        audit_logging_settings : typing.Optional[AuditLoggingSettings]
            Audit Logging settings for the customer. If update_mask is empty then this field will be updated based on UpdateCustomerSettings request.

        vpc_settings : typing.Optional[VpcSettings]
            VPC SC settings for the customer. If update_mask is empty then this field will be updated based on UpdateCustomerSettings request.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Operation]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/settings/customer",
            method="PATCH",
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
                "updateMask": update_mask,
            },
            json={
                "auditLoggingSettings": convert_and_respect_annotation_metadata(
                    object_=audit_logging_settings, annotation=AuditLoggingSettings, direction="write"
                ),
                "vpcSettings": convert_and_respect_annotation_metadata(
                    object_=vpc_settings, annotation=VpcSettings, direction="write"
                ),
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
                    Operation,
                    parse_obj_as(
                        type_=Operation,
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

    def cloudsearch_settings_datasources_list(
        self,
        *,
        xgafv: typing.Optional[CloudsearchSettingsDatasourcesListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchSettingsDatasourcesListRequestAlt] = None,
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
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListDataSourceResponse]:
        """
        Lists datasources. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchSettingsDatasourcesListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchSettingsDatasourcesListRequestAlt]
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
            Maximum number of datasources to fetch in a request. The max value is 1000. The default value is 1000.

        page_token : typing.Optional[str]
            Starting index of the results.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListDataSourceResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/settings/datasources",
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
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListDataSourceResponse,
                    parse_obj_as(
                        type_=ListDataSourceResponse,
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

    def cloudsearch_settings_datasources_create(
        self,
        *,
        xgafv: typing.Optional[CloudsearchSettingsDatasourcesCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchSettingsDatasourcesCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        disable_modifications: typing.Optional[bool] = OMIT,
        disable_serving: typing.Optional[bool] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        indexing_service_accounts: typing.Optional[typing.Sequence[str]] = OMIT,
        items_visibility: typing.Optional[typing.Sequence[GSuitePrincipal]] = OMIT,
        name: typing.Optional[str] = OMIT,
        operation_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        return_thumbnail_urls: typing.Optional[bool] = OMIT,
        short_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Operation]:
        """
        Creates a datasource. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchSettingsDatasourcesCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchSettingsDatasourcesCreateRequestAlt]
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

        disable_modifications : typing.Optional[bool]
            If true, sets the datasource to read-only mode. In read-only mode, the Indexing API rejects any requests to index or delete items in this source. Enabling read-only mode does not stop the processing of previously accepted data.

        disable_serving : typing.Optional[bool]
            Disable serving any search or assist results.

        display_name : typing.Optional[str]
            Required. Display name of the datasource The maximum length is 300 characters.

        indexing_service_accounts : typing.Optional[typing.Sequence[str]]
            List of service accounts that have indexing access.

        items_visibility : typing.Optional[typing.Sequence[GSuitePrincipal]]
            This field restricts visibility to items at the datasource level. Items within the datasource are restricted to the union of users and groups included in this field. Note that, this does not ensure access to a specific item, as users need to have ACL permissions on the contained items. This ensures a high level access on the entire datasource, and that the individual items are not shared outside this visibility.

        name : typing.Optional[str]
            The name of the datasource resource. Format: datasources/{source_id}. The name is ignored when creating a datasource.

        operation_ids : typing.Optional[typing.Sequence[str]]
            IDs of the Long Running Operations (LROs) currently running for this schema.

        return_thumbnail_urls : typing.Optional[bool]
            Can a user request to get thumbnail URI for Items indexed in this data source.

        short_name : typing.Optional[str]
            A short name or alias for the source. This value will be used to match the 'source' operator. For example, if the short name is *<value>* then queries like *source:<value>* will only return results for this source. The value must be unique across all datasources. The value must only contain alphanumeric characters (a-zA-Z0-9). The value cannot start with 'google' and cannot be one of the following: mail, gmail, docs, drive, groups, sites, calendar, hangouts, gplus, keep, people, teams. Its maximum length is 32 characters.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Operation]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/settings/datasources",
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
                "disableModifications": disable_modifications,
                "disableServing": disable_serving,
                "displayName": display_name,
                "indexingServiceAccounts": indexing_service_accounts,
                "itemsVisibility": convert_and_respect_annotation_metadata(
                    object_=items_visibility, annotation=typing.Sequence[GSuitePrincipal], direction="write"
                ),
                "name": name,
                "operationIds": operation_ids,
                "returnThumbnailUrls": return_thumbnail_urls,
                "shortName": short_name,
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
                    Operation,
                    parse_obj_as(
                        type_=Operation,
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

    def cloudsearch_settings_searchapplications_list(
        self,
        *,
        xgafv: typing.Optional[CloudsearchSettingsSearchapplicationsListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchSettingsSearchapplicationsListRequestAlt] = None,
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
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListSearchApplicationsResponse]:
        """
        Lists all search applications. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchSettingsSearchapplicationsListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchSettingsSearchapplicationsListRequestAlt]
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
            The maximum number of items to return.

        page_token : typing.Optional[str]
            The next_page_token value returned from a previous List request, if any. The default value is 10

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ListSearchApplicationsResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/settings/searchapplications",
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
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListSearchApplicationsResponse,
                    parse_obj_as(
                        type_=ListSearchApplicationsResponse,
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

    def cloudsearch_settings_searchapplications_create(
        self,
        *,
        xgafv: typing.Optional[CloudsearchSettingsSearchapplicationsCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchSettingsSearchapplicationsCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        data_source_restrictions: typing.Optional[typing.Sequence[DataSourceRestriction]] = OMIT,
        default_facet_options: typing.Optional[typing.Sequence[FacetOptions]] = OMIT,
        default_sort_options: typing.Optional[SortOptions] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        enable_audit_log: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        operation_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        query_interpretation_config: typing.Optional[QueryInterpretationConfig] = OMIT,
        return_result_thumbnail_urls: typing.Optional[bool] = OMIT,
        scoring_config: typing.Optional[ScoringConfig] = OMIT,
        source_config: typing.Optional[typing.Sequence[SourceConfig]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Operation]:
        """
        Creates a search application. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchSettingsSearchapplicationsCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchSettingsSearchapplicationsCreateRequestAlt]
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

        data_source_restrictions : typing.Optional[typing.Sequence[DataSourceRestriction]]
            Retrictions applied to the configurations. The maximum number of elements is 10.

        default_facet_options : typing.Optional[typing.Sequence[FacetOptions]]
            The default fields for returning facet results. The sources specified here also have been included in data_source_restrictions above.

        default_sort_options : typing.Optional[SortOptions]
            The default options for sorting the search results

        display_name : typing.Optional[str]
            Display name of the Search Application. The maximum length is 300 characters.

        enable_audit_log : typing.Optional[bool]
            Indicates whether audit logging is on/off for requests made for the search application in query APIs.

        name : typing.Optional[str]
            The name of the Search Application. Format: searchapplications/{application_id}.

        operation_ids : typing.Optional[typing.Sequence[str]]
            Output only. IDs of the Long Running Operations (LROs) currently running for this schema. Output only field.

        query_interpretation_config : typing.Optional[QueryInterpretationConfig]
            The default options for query interpretation

        return_result_thumbnail_urls : typing.Optional[bool]
            With each result we should return the URI for its thumbnail (when applicable)

        scoring_config : typing.Optional[ScoringConfig]
            Configuration for ranking results.

        source_config : typing.Optional[typing.Sequence[SourceConfig]]
            Configuration for a sources specified in data_source_restrictions.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Operation]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/settings/searchapplications",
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
                "dataSourceRestrictions": convert_and_respect_annotation_metadata(
                    object_=data_source_restrictions,
                    annotation=typing.Sequence[DataSourceRestriction],
                    direction="write",
                ),
                "defaultFacetOptions": convert_and_respect_annotation_metadata(
                    object_=default_facet_options, annotation=typing.Sequence[FacetOptions], direction="write"
                ),
                "defaultSortOptions": convert_and_respect_annotation_metadata(
                    object_=default_sort_options, annotation=SortOptions, direction="write"
                ),
                "displayName": display_name,
                "enableAuditLog": enable_audit_log,
                "name": name,
                "operationIds": operation_ids,
                "queryInterpretationConfig": convert_and_respect_annotation_metadata(
                    object_=query_interpretation_config, annotation=QueryInterpretationConfig, direction="write"
                ),
                "returnResultThumbnailUrls": return_result_thumbnail_urls,
                "scoringConfig": convert_and_respect_annotation_metadata(
                    object_=scoring_config, annotation=ScoringConfig, direction="write"
                ),
                "sourceConfig": convert_and_respect_annotation_metadata(
                    object_=source_config, annotation=typing.Sequence[SourceConfig], direction="write"
                ),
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
                    Operation,
                    parse_obj_as(
                        type_=Operation,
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

    def cloudsearch_settings_searchapplications_get(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchSettingsSearchapplicationsGetRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchSettingsSearchapplicationsGetRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        debug_options_enable_debugging: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SearchApplication]:
        """
        Gets the specified search application. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        name : str
            The name of the search application. Format: searchapplications/{application_id}.

        xgafv : typing.Optional[CloudsearchSettingsSearchapplicationsGetRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchSettingsSearchapplicationsGetRequestAlt]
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

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SearchApplication]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settings/{encode_path_param(name)}",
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
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SearchApplication,
                    parse_obj_as(
                        type_=SearchApplication,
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

    def cloudsearch_settings_searchapplications_update(
        self,
        name_: str,
        *,
        xgafv: typing.Optional[CloudsearchSettingsSearchapplicationsUpdateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchSettingsSearchapplicationsUpdateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        update_mask: typing.Optional[str] = None,
        data_source_restrictions: typing.Optional[typing.Sequence[DataSourceRestriction]] = OMIT,
        default_facet_options: typing.Optional[typing.Sequence[FacetOptions]] = OMIT,
        default_sort_options: typing.Optional[SortOptions] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        enable_audit_log: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        operation_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        query_interpretation_config: typing.Optional[QueryInterpretationConfig] = OMIT,
        return_result_thumbnail_urls: typing.Optional[bool] = OMIT,
        scoring_config: typing.Optional[ScoringConfig] = OMIT,
        source_config: typing.Optional[typing.Sequence[SourceConfig]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Operation]:
        """
        Updates a search application. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        name_ : str
            The name of the Search Application. Format: searchapplications/{application_id}.

        xgafv : typing.Optional[CloudsearchSettingsSearchapplicationsUpdateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchSettingsSearchapplicationsUpdateRequestAlt]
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

        update_mask : typing.Optional[str]
            Only applies to [`settings.searchapplications.patch`](https://developers.google.com/cloud-search/docs/reference/rest/v1/settings.searchapplications/patch). Update mask to control which fields to update. Example field paths: `search_application.name`, `search_application.displayName`. * If `update_mask` is non-empty, then only the fields specified in the `update_mask` are updated. * If you specify a field in the `update_mask`, but don't specify its value in the `search_application`, then that field is cleared. * If the `update_mask` is not present or empty or has the value `*`, then all fields are updated.

        data_source_restrictions : typing.Optional[typing.Sequence[DataSourceRestriction]]
            Retrictions applied to the configurations. The maximum number of elements is 10.

        default_facet_options : typing.Optional[typing.Sequence[FacetOptions]]
            The default fields for returning facet results. The sources specified here also have been included in data_source_restrictions above.

        default_sort_options : typing.Optional[SortOptions]
            The default options for sorting the search results

        display_name : typing.Optional[str]
            Display name of the Search Application. The maximum length is 300 characters.

        enable_audit_log : typing.Optional[bool]
            Indicates whether audit logging is on/off for requests made for the search application in query APIs.

        name : typing.Optional[str]
            The name of the Search Application. Format: searchapplications/{application_id}.

        operation_ids : typing.Optional[typing.Sequence[str]]
            Output only. IDs of the Long Running Operations (LROs) currently running for this schema. Output only field.

        query_interpretation_config : typing.Optional[QueryInterpretationConfig]
            The default options for query interpretation

        return_result_thumbnail_urls : typing.Optional[bool]
            With each result we should return the URI for its thumbnail (when applicable)

        scoring_config : typing.Optional[ScoringConfig]
            Configuration for ranking results.

        source_config : typing.Optional[typing.Sequence[SourceConfig]]
            Configuration for a sources specified in data_source_restrictions.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Operation]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settings/{encode_path_param(name_)}",
            method="PUT",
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
                "updateMask": update_mask,
            },
            json={
                "dataSourceRestrictions": convert_and_respect_annotation_metadata(
                    object_=data_source_restrictions,
                    annotation=typing.Sequence[DataSourceRestriction],
                    direction="write",
                ),
                "defaultFacetOptions": convert_and_respect_annotation_metadata(
                    object_=default_facet_options, annotation=typing.Sequence[FacetOptions], direction="write"
                ),
                "defaultSortOptions": convert_and_respect_annotation_metadata(
                    object_=default_sort_options, annotation=SortOptions, direction="write"
                ),
                "displayName": display_name,
                "enableAuditLog": enable_audit_log,
                "name": name,
                "operationIds": operation_ids,
                "queryInterpretationConfig": convert_and_respect_annotation_metadata(
                    object_=query_interpretation_config, annotation=QueryInterpretationConfig, direction="write"
                ),
                "returnResultThumbnailUrls": return_result_thumbnail_urls,
                "scoringConfig": convert_and_respect_annotation_metadata(
                    object_=scoring_config, annotation=ScoringConfig, direction="write"
                ),
                "sourceConfig": convert_and_respect_annotation_metadata(
                    object_=source_config, annotation=typing.Sequence[SourceConfig], direction="write"
                ),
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
                    Operation,
                    parse_obj_as(
                        type_=Operation,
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

    def cloudsearch_settings_searchapplications_delete(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchSettingsSearchapplicationsDeleteRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchSettingsSearchapplicationsDeleteRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        debug_options_enable_debugging: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Operation]:
        """
        Deletes a search application. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        name : str
            The name of the search application to be deleted. Format: applications/{application_id}.

        xgafv : typing.Optional[CloudsearchSettingsSearchapplicationsDeleteRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchSettingsSearchapplicationsDeleteRequestAlt]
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

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Operation]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settings/{encode_path_param(name)}",
            method="DELETE",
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
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Operation,
                    parse_obj_as(
                        type_=Operation,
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

    def cloudsearch_settings_searchapplications_patch(
        self,
        name_: str,
        *,
        xgafv: typing.Optional[CloudsearchSettingsSearchapplicationsPatchRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchSettingsSearchapplicationsPatchRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        update_mask: typing.Optional[str] = None,
        data_source_restrictions: typing.Optional[typing.Sequence[DataSourceRestriction]] = OMIT,
        default_facet_options: typing.Optional[typing.Sequence[FacetOptions]] = OMIT,
        default_sort_options: typing.Optional[SortOptions] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        enable_audit_log: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        operation_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        query_interpretation_config: typing.Optional[QueryInterpretationConfig] = OMIT,
        return_result_thumbnail_urls: typing.Optional[bool] = OMIT,
        scoring_config: typing.Optional[ScoringConfig] = OMIT,
        source_config: typing.Optional[typing.Sequence[SourceConfig]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Operation]:
        """
        Updates a search application. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        name_ : str
            The name of the Search Application. Format: searchapplications/{application_id}.

        xgafv : typing.Optional[CloudsearchSettingsSearchapplicationsPatchRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchSettingsSearchapplicationsPatchRequestAlt]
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

        update_mask : typing.Optional[str]
            Only applies to [`settings.searchapplications.patch`](https://developers.google.com/cloud-search/docs/reference/rest/v1/settings.searchapplications/patch). Update mask to control which fields to update. Example field paths: `search_application.name`, `search_application.displayName`. * If `update_mask` is non-empty, then only the fields specified in the `update_mask` are updated. * If you specify a field in the `update_mask`, but don't specify its value in the `search_application`, then that field is cleared. * If the `update_mask` is not present or empty or has the value `*`, then all fields are updated.

        data_source_restrictions : typing.Optional[typing.Sequence[DataSourceRestriction]]
            Retrictions applied to the configurations. The maximum number of elements is 10.

        default_facet_options : typing.Optional[typing.Sequence[FacetOptions]]
            The default fields for returning facet results. The sources specified here also have been included in data_source_restrictions above.

        default_sort_options : typing.Optional[SortOptions]
            The default options for sorting the search results

        display_name : typing.Optional[str]
            Display name of the Search Application. The maximum length is 300 characters.

        enable_audit_log : typing.Optional[bool]
            Indicates whether audit logging is on/off for requests made for the search application in query APIs.

        name : typing.Optional[str]
            The name of the Search Application. Format: searchapplications/{application_id}.

        operation_ids : typing.Optional[typing.Sequence[str]]
            Output only. IDs of the Long Running Operations (LROs) currently running for this schema. Output only field.

        query_interpretation_config : typing.Optional[QueryInterpretationConfig]
            The default options for query interpretation

        return_result_thumbnail_urls : typing.Optional[bool]
            With each result we should return the URI for its thumbnail (when applicable)

        scoring_config : typing.Optional[ScoringConfig]
            Configuration for ranking results.

        source_config : typing.Optional[typing.Sequence[SourceConfig]]
            Configuration for a sources specified in data_source_restrictions.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Operation]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settings/{encode_path_param(name_)}",
            method="PATCH",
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
                "updateMask": update_mask,
            },
            json={
                "dataSourceRestrictions": convert_and_respect_annotation_metadata(
                    object_=data_source_restrictions,
                    annotation=typing.Sequence[DataSourceRestriction],
                    direction="write",
                ),
                "defaultFacetOptions": convert_and_respect_annotation_metadata(
                    object_=default_facet_options, annotation=typing.Sequence[FacetOptions], direction="write"
                ),
                "defaultSortOptions": convert_and_respect_annotation_metadata(
                    object_=default_sort_options, annotation=SortOptions, direction="write"
                ),
                "displayName": display_name,
                "enableAuditLog": enable_audit_log,
                "name": name,
                "operationIds": operation_ids,
                "queryInterpretationConfig": convert_and_respect_annotation_metadata(
                    object_=query_interpretation_config, annotation=QueryInterpretationConfig, direction="write"
                ),
                "returnResultThumbnailUrls": return_result_thumbnail_urls,
                "scoringConfig": convert_and_respect_annotation_metadata(
                    object_=scoring_config, annotation=ScoringConfig, direction="write"
                ),
                "sourceConfig": convert_and_respect_annotation_metadata(
                    object_=source_config, annotation=typing.Sequence[SourceConfig], direction="write"
                ),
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
                    Operation,
                    parse_obj_as(
                        type_=Operation,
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

    def cloudsearch_settings_searchapplications_reset(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchSettingsSearchapplicationsResetRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchSettingsSearchapplicationsResetRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        debug_options: typing.Optional[DebugOptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Operation]:
        """
        Resets a search application to default settings. This will return an empty response. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        name : str
            The name of the search application to be reset. Format: applications/{application_id}.

        xgafv : typing.Optional[CloudsearchSettingsSearchapplicationsResetRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchSettingsSearchapplicationsResetRequestAlt]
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

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Operation]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/settings/{encode_path_param(name)}:reset",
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
                    Operation,
                    parse_obj_as(
                        type_=Operation,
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


class AsyncRawSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def cloudsearch_settings_get_customer(
        self,
        *,
        xgafv: typing.Optional[CloudsearchSettingsGetCustomerRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchSettingsGetCustomerRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CustomerSettings]:
        """
        Get customer settings. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchSettingsGetCustomerRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchSettingsGetCustomerRequestAlt]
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

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CustomerSettings]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/settings/customer",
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
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CustomerSettings,
                    parse_obj_as(
                        type_=CustomerSettings,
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

    async def cloudsearch_settings_update_customer(
        self,
        *,
        xgafv: typing.Optional[CloudsearchSettingsUpdateCustomerRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchSettingsUpdateCustomerRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        update_mask: typing.Optional[str] = None,
        audit_logging_settings: typing.Optional[AuditLoggingSettings] = OMIT,
        vpc_settings: typing.Optional[VpcSettings] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Operation]:
        """
        Update customer settings. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchSettingsUpdateCustomerRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchSettingsUpdateCustomerRequestAlt]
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

        update_mask : typing.Optional[str]
            Update mask to control which fields get updated. If you specify a field in the update_mask but don't specify its value here, that field will be cleared. If the mask is not present or empty, all fields will be updated. Currently supported field paths: vpc_settings and audit_logging_settings

        audit_logging_settings : typing.Optional[AuditLoggingSettings]
            Audit Logging settings for the customer. If update_mask is empty then this field will be updated based on UpdateCustomerSettings request.

        vpc_settings : typing.Optional[VpcSettings]
            VPC SC settings for the customer. If update_mask is empty then this field will be updated based on UpdateCustomerSettings request.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Operation]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/settings/customer",
            method="PATCH",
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
                "updateMask": update_mask,
            },
            json={
                "auditLoggingSettings": convert_and_respect_annotation_metadata(
                    object_=audit_logging_settings, annotation=AuditLoggingSettings, direction="write"
                ),
                "vpcSettings": convert_and_respect_annotation_metadata(
                    object_=vpc_settings, annotation=VpcSettings, direction="write"
                ),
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
                    Operation,
                    parse_obj_as(
                        type_=Operation,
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

    async def cloudsearch_settings_datasources_list(
        self,
        *,
        xgafv: typing.Optional[CloudsearchSettingsDatasourcesListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchSettingsDatasourcesListRequestAlt] = None,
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
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListDataSourceResponse]:
        """
        Lists datasources. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchSettingsDatasourcesListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchSettingsDatasourcesListRequestAlt]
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
            Maximum number of datasources to fetch in a request. The max value is 1000. The default value is 1000.

        page_token : typing.Optional[str]
            Starting index of the results.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListDataSourceResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/settings/datasources",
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
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListDataSourceResponse,
                    parse_obj_as(
                        type_=ListDataSourceResponse,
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

    async def cloudsearch_settings_datasources_create(
        self,
        *,
        xgafv: typing.Optional[CloudsearchSettingsDatasourcesCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchSettingsDatasourcesCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        disable_modifications: typing.Optional[bool] = OMIT,
        disable_serving: typing.Optional[bool] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        indexing_service_accounts: typing.Optional[typing.Sequence[str]] = OMIT,
        items_visibility: typing.Optional[typing.Sequence[GSuitePrincipal]] = OMIT,
        name: typing.Optional[str] = OMIT,
        operation_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        return_thumbnail_urls: typing.Optional[bool] = OMIT,
        short_name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Operation]:
        """
        Creates a datasource. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchSettingsDatasourcesCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchSettingsDatasourcesCreateRequestAlt]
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

        disable_modifications : typing.Optional[bool]
            If true, sets the datasource to read-only mode. In read-only mode, the Indexing API rejects any requests to index or delete items in this source. Enabling read-only mode does not stop the processing of previously accepted data.

        disable_serving : typing.Optional[bool]
            Disable serving any search or assist results.

        display_name : typing.Optional[str]
            Required. Display name of the datasource The maximum length is 300 characters.

        indexing_service_accounts : typing.Optional[typing.Sequence[str]]
            List of service accounts that have indexing access.

        items_visibility : typing.Optional[typing.Sequence[GSuitePrincipal]]
            This field restricts visibility to items at the datasource level. Items within the datasource are restricted to the union of users and groups included in this field. Note that, this does not ensure access to a specific item, as users need to have ACL permissions on the contained items. This ensures a high level access on the entire datasource, and that the individual items are not shared outside this visibility.

        name : typing.Optional[str]
            The name of the datasource resource. Format: datasources/{source_id}. The name is ignored when creating a datasource.

        operation_ids : typing.Optional[typing.Sequence[str]]
            IDs of the Long Running Operations (LROs) currently running for this schema.

        return_thumbnail_urls : typing.Optional[bool]
            Can a user request to get thumbnail URI for Items indexed in this data source.

        short_name : typing.Optional[str]
            A short name or alias for the source. This value will be used to match the 'source' operator. For example, if the short name is *<value>* then queries like *source:<value>* will only return results for this source. The value must be unique across all datasources. The value must only contain alphanumeric characters (a-zA-Z0-9). The value cannot start with 'google' and cannot be one of the following: mail, gmail, docs, drive, groups, sites, calendar, hangouts, gplus, keep, people, teams. Its maximum length is 32 characters.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Operation]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/settings/datasources",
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
                "disableModifications": disable_modifications,
                "disableServing": disable_serving,
                "displayName": display_name,
                "indexingServiceAccounts": indexing_service_accounts,
                "itemsVisibility": convert_and_respect_annotation_metadata(
                    object_=items_visibility, annotation=typing.Sequence[GSuitePrincipal], direction="write"
                ),
                "name": name,
                "operationIds": operation_ids,
                "returnThumbnailUrls": return_thumbnail_urls,
                "shortName": short_name,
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
                    Operation,
                    parse_obj_as(
                        type_=Operation,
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

    async def cloudsearch_settings_searchapplications_list(
        self,
        *,
        xgafv: typing.Optional[CloudsearchSettingsSearchapplicationsListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchSettingsSearchapplicationsListRequestAlt] = None,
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
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListSearchApplicationsResponse]:
        """
        Lists all search applications. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchSettingsSearchapplicationsListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchSettingsSearchapplicationsListRequestAlt]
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
            The maximum number of items to return.

        page_token : typing.Optional[str]
            The next_page_token value returned from a previous List request, if any. The default value is 10

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ListSearchApplicationsResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/settings/searchapplications",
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
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListSearchApplicationsResponse,
                    parse_obj_as(
                        type_=ListSearchApplicationsResponse,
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

    async def cloudsearch_settings_searchapplications_create(
        self,
        *,
        xgafv: typing.Optional[CloudsearchSettingsSearchapplicationsCreateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchSettingsSearchapplicationsCreateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        data_source_restrictions: typing.Optional[typing.Sequence[DataSourceRestriction]] = OMIT,
        default_facet_options: typing.Optional[typing.Sequence[FacetOptions]] = OMIT,
        default_sort_options: typing.Optional[SortOptions] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        enable_audit_log: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        operation_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        query_interpretation_config: typing.Optional[QueryInterpretationConfig] = OMIT,
        return_result_thumbnail_urls: typing.Optional[bool] = OMIT,
        scoring_config: typing.Optional[ScoringConfig] = OMIT,
        source_config: typing.Optional[typing.Sequence[SourceConfig]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Operation]:
        """
        Creates a search application. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchSettingsSearchapplicationsCreateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchSettingsSearchapplicationsCreateRequestAlt]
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

        data_source_restrictions : typing.Optional[typing.Sequence[DataSourceRestriction]]
            Retrictions applied to the configurations. The maximum number of elements is 10.

        default_facet_options : typing.Optional[typing.Sequence[FacetOptions]]
            The default fields for returning facet results. The sources specified here also have been included in data_source_restrictions above.

        default_sort_options : typing.Optional[SortOptions]
            The default options for sorting the search results

        display_name : typing.Optional[str]
            Display name of the Search Application. The maximum length is 300 characters.

        enable_audit_log : typing.Optional[bool]
            Indicates whether audit logging is on/off for requests made for the search application in query APIs.

        name : typing.Optional[str]
            The name of the Search Application. Format: searchapplications/{application_id}.

        operation_ids : typing.Optional[typing.Sequence[str]]
            Output only. IDs of the Long Running Operations (LROs) currently running for this schema. Output only field.

        query_interpretation_config : typing.Optional[QueryInterpretationConfig]
            The default options for query interpretation

        return_result_thumbnail_urls : typing.Optional[bool]
            With each result we should return the URI for its thumbnail (when applicable)

        scoring_config : typing.Optional[ScoringConfig]
            Configuration for ranking results.

        source_config : typing.Optional[typing.Sequence[SourceConfig]]
            Configuration for a sources specified in data_source_restrictions.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Operation]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/settings/searchapplications",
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
                "dataSourceRestrictions": convert_and_respect_annotation_metadata(
                    object_=data_source_restrictions,
                    annotation=typing.Sequence[DataSourceRestriction],
                    direction="write",
                ),
                "defaultFacetOptions": convert_and_respect_annotation_metadata(
                    object_=default_facet_options, annotation=typing.Sequence[FacetOptions], direction="write"
                ),
                "defaultSortOptions": convert_and_respect_annotation_metadata(
                    object_=default_sort_options, annotation=SortOptions, direction="write"
                ),
                "displayName": display_name,
                "enableAuditLog": enable_audit_log,
                "name": name,
                "operationIds": operation_ids,
                "queryInterpretationConfig": convert_and_respect_annotation_metadata(
                    object_=query_interpretation_config, annotation=QueryInterpretationConfig, direction="write"
                ),
                "returnResultThumbnailUrls": return_result_thumbnail_urls,
                "scoringConfig": convert_and_respect_annotation_metadata(
                    object_=scoring_config, annotation=ScoringConfig, direction="write"
                ),
                "sourceConfig": convert_and_respect_annotation_metadata(
                    object_=source_config, annotation=typing.Sequence[SourceConfig], direction="write"
                ),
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
                    Operation,
                    parse_obj_as(
                        type_=Operation,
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

    async def cloudsearch_settings_searchapplications_get(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchSettingsSearchapplicationsGetRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchSettingsSearchapplicationsGetRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        debug_options_enable_debugging: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SearchApplication]:
        """
        Gets the specified search application. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        name : str
            The name of the search application. Format: searchapplications/{application_id}.

        xgafv : typing.Optional[CloudsearchSettingsSearchapplicationsGetRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchSettingsSearchapplicationsGetRequestAlt]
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

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SearchApplication]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settings/{encode_path_param(name)}",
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
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SearchApplication,
                    parse_obj_as(
                        type_=SearchApplication,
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

    async def cloudsearch_settings_searchapplications_update(
        self,
        name_: str,
        *,
        xgafv: typing.Optional[CloudsearchSettingsSearchapplicationsUpdateRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchSettingsSearchapplicationsUpdateRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        update_mask: typing.Optional[str] = None,
        data_source_restrictions: typing.Optional[typing.Sequence[DataSourceRestriction]] = OMIT,
        default_facet_options: typing.Optional[typing.Sequence[FacetOptions]] = OMIT,
        default_sort_options: typing.Optional[SortOptions] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        enable_audit_log: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        operation_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        query_interpretation_config: typing.Optional[QueryInterpretationConfig] = OMIT,
        return_result_thumbnail_urls: typing.Optional[bool] = OMIT,
        scoring_config: typing.Optional[ScoringConfig] = OMIT,
        source_config: typing.Optional[typing.Sequence[SourceConfig]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Operation]:
        """
        Updates a search application. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        name_ : str
            The name of the Search Application. Format: searchapplications/{application_id}.

        xgafv : typing.Optional[CloudsearchSettingsSearchapplicationsUpdateRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchSettingsSearchapplicationsUpdateRequestAlt]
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

        update_mask : typing.Optional[str]
            Only applies to [`settings.searchapplications.patch`](https://developers.google.com/cloud-search/docs/reference/rest/v1/settings.searchapplications/patch). Update mask to control which fields to update. Example field paths: `search_application.name`, `search_application.displayName`. * If `update_mask` is non-empty, then only the fields specified in the `update_mask` are updated. * If you specify a field in the `update_mask`, but don't specify its value in the `search_application`, then that field is cleared. * If the `update_mask` is not present or empty or has the value `*`, then all fields are updated.

        data_source_restrictions : typing.Optional[typing.Sequence[DataSourceRestriction]]
            Retrictions applied to the configurations. The maximum number of elements is 10.

        default_facet_options : typing.Optional[typing.Sequence[FacetOptions]]
            The default fields for returning facet results. The sources specified here also have been included in data_source_restrictions above.

        default_sort_options : typing.Optional[SortOptions]
            The default options for sorting the search results

        display_name : typing.Optional[str]
            Display name of the Search Application. The maximum length is 300 characters.

        enable_audit_log : typing.Optional[bool]
            Indicates whether audit logging is on/off for requests made for the search application in query APIs.

        name : typing.Optional[str]
            The name of the Search Application. Format: searchapplications/{application_id}.

        operation_ids : typing.Optional[typing.Sequence[str]]
            Output only. IDs of the Long Running Operations (LROs) currently running for this schema. Output only field.

        query_interpretation_config : typing.Optional[QueryInterpretationConfig]
            The default options for query interpretation

        return_result_thumbnail_urls : typing.Optional[bool]
            With each result we should return the URI for its thumbnail (when applicable)

        scoring_config : typing.Optional[ScoringConfig]
            Configuration for ranking results.

        source_config : typing.Optional[typing.Sequence[SourceConfig]]
            Configuration for a sources specified in data_source_restrictions.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Operation]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settings/{encode_path_param(name_)}",
            method="PUT",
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
                "updateMask": update_mask,
            },
            json={
                "dataSourceRestrictions": convert_and_respect_annotation_metadata(
                    object_=data_source_restrictions,
                    annotation=typing.Sequence[DataSourceRestriction],
                    direction="write",
                ),
                "defaultFacetOptions": convert_and_respect_annotation_metadata(
                    object_=default_facet_options, annotation=typing.Sequence[FacetOptions], direction="write"
                ),
                "defaultSortOptions": convert_and_respect_annotation_metadata(
                    object_=default_sort_options, annotation=SortOptions, direction="write"
                ),
                "displayName": display_name,
                "enableAuditLog": enable_audit_log,
                "name": name,
                "operationIds": operation_ids,
                "queryInterpretationConfig": convert_and_respect_annotation_metadata(
                    object_=query_interpretation_config, annotation=QueryInterpretationConfig, direction="write"
                ),
                "returnResultThumbnailUrls": return_result_thumbnail_urls,
                "scoringConfig": convert_and_respect_annotation_metadata(
                    object_=scoring_config, annotation=ScoringConfig, direction="write"
                ),
                "sourceConfig": convert_and_respect_annotation_metadata(
                    object_=source_config, annotation=typing.Sequence[SourceConfig], direction="write"
                ),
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
                    Operation,
                    parse_obj_as(
                        type_=Operation,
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

    async def cloudsearch_settings_searchapplications_delete(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchSettingsSearchapplicationsDeleteRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchSettingsSearchapplicationsDeleteRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        debug_options_enable_debugging: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Operation]:
        """
        Deletes a search application. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        name : str
            The name of the search application to be deleted. Format: applications/{application_id}.

        xgafv : typing.Optional[CloudsearchSettingsSearchapplicationsDeleteRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchSettingsSearchapplicationsDeleteRequestAlt]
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

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Operation]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settings/{encode_path_param(name)}",
            method="DELETE",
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
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Operation,
                    parse_obj_as(
                        type_=Operation,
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

    async def cloudsearch_settings_searchapplications_patch(
        self,
        name_: str,
        *,
        xgafv: typing.Optional[CloudsearchSettingsSearchapplicationsPatchRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchSettingsSearchapplicationsPatchRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        update_mask: typing.Optional[str] = None,
        data_source_restrictions: typing.Optional[typing.Sequence[DataSourceRestriction]] = OMIT,
        default_facet_options: typing.Optional[typing.Sequence[FacetOptions]] = OMIT,
        default_sort_options: typing.Optional[SortOptions] = OMIT,
        display_name: typing.Optional[str] = OMIT,
        enable_audit_log: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        operation_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        query_interpretation_config: typing.Optional[QueryInterpretationConfig] = OMIT,
        return_result_thumbnail_urls: typing.Optional[bool] = OMIT,
        scoring_config: typing.Optional[ScoringConfig] = OMIT,
        source_config: typing.Optional[typing.Sequence[SourceConfig]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Operation]:
        """
        Updates a search application. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        name_ : str
            The name of the Search Application. Format: searchapplications/{application_id}.

        xgafv : typing.Optional[CloudsearchSettingsSearchapplicationsPatchRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchSettingsSearchapplicationsPatchRequestAlt]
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

        update_mask : typing.Optional[str]
            Only applies to [`settings.searchapplications.patch`](https://developers.google.com/cloud-search/docs/reference/rest/v1/settings.searchapplications/patch). Update mask to control which fields to update. Example field paths: `search_application.name`, `search_application.displayName`. * If `update_mask` is non-empty, then only the fields specified in the `update_mask` are updated. * If you specify a field in the `update_mask`, but don't specify its value in the `search_application`, then that field is cleared. * If the `update_mask` is not present or empty or has the value `*`, then all fields are updated.

        data_source_restrictions : typing.Optional[typing.Sequence[DataSourceRestriction]]
            Retrictions applied to the configurations. The maximum number of elements is 10.

        default_facet_options : typing.Optional[typing.Sequence[FacetOptions]]
            The default fields for returning facet results. The sources specified here also have been included in data_source_restrictions above.

        default_sort_options : typing.Optional[SortOptions]
            The default options for sorting the search results

        display_name : typing.Optional[str]
            Display name of the Search Application. The maximum length is 300 characters.

        enable_audit_log : typing.Optional[bool]
            Indicates whether audit logging is on/off for requests made for the search application in query APIs.

        name : typing.Optional[str]
            The name of the Search Application. Format: searchapplications/{application_id}.

        operation_ids : typing.Optional[typing.Sequence[str]]
            Output only. IDs of the Long Running Operations (LROs) currently running for this schema. Output only field.

        query_interpretation_config : typing.Optional[QueryInterpretationConfig]
            The default options for query interpretation

        return_result_thumbnail_urls : typing.Optional[bool]
            With each result we should return the URI for its thumbnail (when applicable)

        scoring_config : typing.Optional[ScoringConfig]
            Configuration for ranking results.

        source_config : typing.Optional[typing.Sequence[SourceConfig]]
            Configuration for a sources specified in data_source_restrictions.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Operation]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settings/{encode_path_param(name_)}",
            method="PATCH",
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
                "updateMask": update_mask,
            },
            json={
                "dataSourceRestrictions": convert_and_respect_annotation_metadata(
                    object_=data_source_restrictions,
                    annotation=typing.Sequence[DataSourceRestriction],
                    direction="write",
                ),
                "defaultFacetOptions": convert_and_respect_annotation_metadata(
                    object_=default_facet_options, annotation=typing.Sequence[FacetOptions], direction="write"
                ),
                "defaultSortOptions": convert_and_respect_annotation_metadata(
                    object_=default_sort_options, annotation=SortOptions, direction="write"
                ),
                "displayName": display_name,
                "enableAuditLog": enable_audit_log,
                "name": name,
                "operationIds": operation_ids,
                "queryInterpretationConfig": convert_and_respect_annotation_metadata(
                    object_=query_interpretation_config, annotation=QueryInterpretationConfig, direction="write"
                ),
                "returnResultThumbnailUrls": return_result_thumbnail_urls,
                "scoringConfig": convert_and_respect_annotation_metadata(
                    object_=scoring_config, annotation=ScoringConfig, direction="write"
                ),
                "sourceConfig": convert_and_respect_annotation_metadata(
                    object_=source_config, annotation=typing.Sequence[SourceConfig], direction="write"
                ),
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
                    Operation,
                    parse_obj_as(
                        type_=Operation,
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

    async def cloudsearch_settings_searchapplications_reset(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchSettingsSearchapplicationsResetRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchSettingsSearchapplicationsResetRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        debug_options: typing.Optional[DebugOptions] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Operation]:
        """
        Resets a search application to default settings. This will return an empty response. **Note:** This API requires an admin account to execute.

        Parameters
        ----------
        name : str
            The name of the search application to be reset. Format: applications/{application_id}.

        xgafv : typing.Optional[CloudsearchSettingsSearchapplicationsResetRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchSettingsSearchapplicationsResetRequestAlt]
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

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Operation]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/settings/{encode_path_param(name)}:reset",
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
                    Operation,
                    parse_obj_as(
                        type_=Operation,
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
