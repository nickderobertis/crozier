

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.get_customer_index_stats_response import GetCustomerIndexStatsResponse
from ..types.get_customer_query_stats_response import GetCustomerQueryStatsResponse
from ..types.get_customer_search_application_stats_response import GetCustomerSearchApplicationStatsResponse
from ..types.get_customer_session_stats_response import GetCustomerSessionStatsResponse
from ..types.get_customer_user_stats_response import GetCustomerUserStatsResponse
from ..types.get_data_source_index_stats_response import GetDataSourceIndexStatsResponse
from ..types.get_search_application_query_stats_response import GetSearchApplicationQueryStatsResponse
from ..types.get_search_application_session_stats_response import GetSearchApplicationSessionStatsResponse
from ..types.get_search_application_user_stats_response import GetSearchApplicationUserStatsResponse
from .types.cloudsearch_stats_get_index_request_alt import CloudsearchStatsGetIndexRequestAlt
from .types.cloudsearch_stats_get_index_request_xgafv import CloudsearchStatsGetIndexRequestXgafv
from .types.cloudsearch_stats_get_query_request_alt import CloudsearchStatsGetQueryRequestAlt
from .types.cloudsearch_stats_get_query_request_xgafv import CloudsearchStatsGetQueryRequestXgafv
from .types.cloudsearch_stats_get_searchapplication_request_alt import CloudsearchStatsGetSearchapplicationRequestAlt
from .types.cloudsearch_stats_get_searchapplication_request_xgafv import (
    CloudsearchStatsGetSearchapplicationRequestXgafv,
)
from .types.cloudsearch_stats_get_session_request_alt import CloudsearchStatsGetSessionRequestAlt
from .types.cloudsearch_stats_get_session_request_xgafv import CloudsearchStatsGetSessionRequestXgafv
from .types.cloudsearch_stats_get_user_request_alt import CloudsearchStatsGetUserRequestAlt
from .types.cloudsearch_stats_get_user_request_xgafv import CloudsearchStatsGetUserRequestXgafv
from .types.cloudsearch_stats_index_datasources_get_request_alt import CloudsearchStatsIndexDatasourcesGetRequestAlt
from .types.cloudsearch_stats_index_datasources_get_request_xgafv import CloudsearchStatsIndexDatasourcesGetRequestXgafv
from .types.cloudsearch_stats_query_searchapplications_get_request_alt import (
    CloudsearchStatsQuerySearchapplicationsGetRequestAlt,
)
from .types.cloudsearch_stats_query_searchapplications_get_request_xgafv import (
    CloudsearchStatsQuerySearchapplicationsGetRequestXgafv,
)
from .types.cloudsearch_stats_session_searchapplications_get_request_alt import (
    CloudsearchStatsSessionSearchapplicationsGetRequestAlt,
)
from .types.cloudsearch_stats_session_searchapplications_get_request_xgafv import (
    CloudsearchStatsSessionSearchapplicationsGetRequestXgafv,
)
from .types.cloudsearch_stats_user_searchapplications_get_request_alt import (
    CloudsearchStatsUserSearchapplicationsGetRequestAlt,
)
from .types.cloudsearch_stats_user_searchapplications_get_request_xgafv import (
    CloudsearchStatsUserSearchapplicationsGetRequestXgafv,
)
from pydantic import ValidationError


class RawStatsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def cloudsearch_stats_get_index(
        self,
        *,
        xgafv: typing.Optional[CloudsearchStatsGetIndexRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchStatsGetIndexRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        from_date_day: typing.Optional[int] = None,
        from_date_month: typing.Optional[int] = None,
        from_date_year: typing.Optional[int] = None,
        to_date_day: typing.Optional[int] = None,
        to_date_month: typing.Optional[int] = None,
        to_date_year: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetCustomerIndexStatsResponse]:
        """
        Gets indexed item statistics aggreggated across all data sources. This API only returns statistics for previous dates; it doesn't return statistics for the current day. **Note:** This API requires a standard end user account to execute.

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchStatsGetIndexRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchStatsGetIndexRequestAlt]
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

        from_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        from_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        from_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        to_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        to_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        to_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetCustomerIndexStatsResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/stats/index",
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
                "fromDate.day": from_date_day,
                "fromDate.month": from_date_month,
                "fromDate.year": from_date_year,
                "toDate.day": to_date_day,
                "toDate.month": to_date_month,
                "toDate.year": to_date_year,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCustomerIndexStatsResponse,
                    parse_obj_as(
                        type_=GetCustomerIndexStatsResponse,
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

    def cloudsearch_stats_index_datasources_get(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchStatsIndexDatasourcesGetRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchStatsIndexDatasourcesGetRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        from_date_day: typing.Optional[int] = None,
        from_date_month: typing.Optional[int] = None,
        from_date_year: typing.Optional[int] = None,
        to_date_day: typing.Optional[int] = None,
        to_date_month: typing.Optional[int] = None,
        to_date_year: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetDataSourceIndexStatsResponse]:
        """
        Gets indexed item statistics for a single data source. **Note:** This API requires a standard end user account to execute.

        Parameters
        ----------
        name : str
            The resource id of the data source to retrieve statistics for, in the following format: "datasources/{source_id}"

        xgafv : typing.Optional[CloudsearchStatsIndexDatasourcesGetRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchStatsIndexDatasourcesGetRequestAlt]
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

        from_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        from_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        from_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        to_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        to_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        to_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetDataSourceIndexStatsResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/stats/index/{encode_path_param(name)}",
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
                "fromDate.day": from_date_day,
                "fromDate.month": from_date_month,
                "fromDate.year": from_date_year,
                "toDate.day": to_date_day,
                "toDate.month": to_date_month,
                "toDate.year": to_date_year,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetDataSourceIndexStatsResponse,
                    parse_obj_as(
                        type_=GetDataSourceIndexStatsResponse,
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

    def cloudsearch_stats_get_query(
        self,
        *,
        xgafv: typing.Optional[CloudsearchStatsGetQueryRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchStatsGetQueryRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        from_date_day: typing.Optional[int] = None,
        from_date_month: typing.Optional[int] = None,
        from_date_year: typing.Optional[int] = None,
        to_date_day: typing.Optional[int] = None,
        to_date_month: typing.Optional[int] = None,
        to_date_year: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetCustomerQueryStatsResponse]:
        """
        Get the query statistics for customer. **Note:** This API requires a standard end user account to execute.

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchStatsGetQueryRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchStatsGetQueryRequestAlt]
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

        from_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        from_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        from_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        to_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        to_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        to_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetCustomerQueryStatsResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/stats/query",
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
                "fromDate.day": from_date_day,
                "fromDate.month": from_date_month,
                "fromDate.year": from_date_year,
                "toDate.day": to_date_day,
                "toDate.month": to_date_month,
                "toDate.year": to_date_year,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCustomerQueryStatsResponse,
                    parse_obj_as(
                        type_=GetCustomerQueryStatsResponse,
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

    def cloudsearch_stats_query_searchapplications_get(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchStatsQuerySearchapplicationsGetRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchStatsQuerySearchapplicationsGetRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        from_date_day: typing.Optional[int] = None,
        from_date_month: typing.Optional[int] = None,
        from_date_year: typing.Optional[int] = None,
        to_date_day: typing.Optional[int] = None,
        to_date_month: typing.Optional[int] = None,
        to_date_year: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetSearchApplicationQueryStatsResponse]:
        """
        Get the query statistics for search application. **Note:** This API requires a standard end user account to execute.

        Parameters
        ----------
        name : str
            The resource id of the search application query stats, in the following format: searchapplications/{application_id}

        xgafv : typing.Optional[CloudsearchStatsQuerySearchapplicationsGetRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchStatsQuerySearchapplicationsGetRequestAlt]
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

        from_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        from_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        from_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        to_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        to_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        to_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetSearchApplicationQueryStatsResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/stats/query/{encode_path_param(name)}",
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
                "fromDate.day": from_date_day,
                "fromDate.month": from_date_month,
                "fromDate.year": from_date_year,
                "toDate.day": to_date_day,
                "toDate.month": to_date_month,
                "toDate.year": to_date_year,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetSearchApplicationQueryStatsResponse,
                    parse_obj_as(
                        type_=GetSearchApplicationQueryStatsResponse,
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

    def cloudsearch_stats_get_searchapplication(
        self,
        *,
        xgafv: typing.Optional[CloudsearchStatsGetSearchapplicationRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchStatsGetSearchapplicationRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        end_date_day: typing.Optional[int] = None,
        end_date_month: typing.Optional[int] = None,
        end_date_year: typing.Optional[int] = None,
        start_date_day: typing.Optional[int] = None,
        start_date_month: typing.Optional[int] = None,
        start_date_year: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetCustomerSearchApplicationStatsResponse]:
        """
        Get search application stats for customer. **Note:** This API requires a standard end user account to execute.

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchStatsGetSearchapplicationRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchStatsGetSearchapplicationRequestAlt]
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

        end_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        end_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        end_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        start_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        start_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        start_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetCustomerSearchApplicationStatsResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/stats/searchapplication",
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
                "endDate.day": end_date_day,
                "endDate.month": end_date_month,
                "endDate.year": end_date_year,
                "startDate.day": start_date_day,
                "startDate.month": start_date_month,
                "startDate.year": start_date_year,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCustomerSearchApplicationStatsResponse,
                    parse_obj_as(
                        type_=GetCustomerSearchApplicationStatsResponse,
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

    def cloudsearch_stats_get_session(
        self,
        *,
        xgafv: typing.Optional[CloudsearchStatsGetSessionRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchStatsGetSessionRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        from_date_day: typing.Optional[int] = None,
        from_date_month: typing.Optional[int] = None,
        from_date_year: typing.Optional[int] = None,
        to_date_day: typing.Optional[int] = None,
        to_date_month: typing.Optional[int] = None,
        to_date_year: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetCustomerSessionStatsResponse]:
        """
        Get the # of search sessions, % of successful sessions with a click query statistics for customer. **Note:** This API requires a standard end user account to execute.

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchStatsGetSessionRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchStatsGetSessionRequestAlt]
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

        from_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        from_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        from_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        to_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        to_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        to_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetCustomerSessionStatsResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/stats/session",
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
                "fromDate.day": from_date_day,
                "fromDate.month": from_date_month,
                "fromDate.year": from_date_year,
                "toDate.day": to_date_day,
                "toDate.month": to_date_month,
                "toDate.year": to_date_year,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCustomerSessionStatsResponse,
                    parse_obj_as(
                        type_=GetCustomerSessionStatsResponse,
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

    def cloudsearch_stats_session_searchapplications_get(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchStatsSessionSearchapplicationsGetRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchStatsSessionSearchapplicationsGetRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        from_date_day: typing.Optional[int] = None,
        from_date_month: typing.Optional[int] = None,
        from_date_year: typing.Optional[int] = None,
        to_date_day: typing.Optional[int] = None,
        to_date_month: typing.Optional[int] = None,
        to_date_year: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetSearchApplicationSessionStatsResponse]:
        """
        Get the # of search sessions, % of successful sessions with a click query statistics for search application. **Note:** This API requires a standard end user account to execute.

        Parameters
        ----------
        name : str
            The resource id of the search application session stats, in the following format: searchapplications/{application_id}

        xgafv : typing.Optional[CloudsearchStatsSessionSearchapplicationsGetRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchStatsSessionSearchapplicationsGetRequestAlt]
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

        from_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        from_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        from_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        to_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        to_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        to_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetSearchApplicationSessionStatsResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/stats/session/{encode_path_param(name)}",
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
                "fromDate.day": from_date_day,
                "fromDate.month": from_date_month,
                "fromDate.year": from_date_year,
                "toDate.day": to_date_day,
                "toDate.month": to_date_month,
                "toDate.year": to_date_year,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetSearchApplicationSessionStatsResponse,
                    parse_obj_as(
                        type_=GetSearchApplicationSessionStatsResponse,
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

    def cloudsearch_stats_get_user(
        self,
        *,
        xgafv: typing.Optional[CloudsearchStatsGetUserRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchStatsGetUserRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        from_date_day: typing.Optional[int] = None,
        from_date_month: typing.Optional[int] = None,
        from_date_year: typing.Optional[int] = None,
        to_date_day: typing.Optional[int] = None,
        to_date_month: typing.Optional[int] = None,
        to_date_year: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetCustomerUserStatsResponse]:
        """
        Get the users statistics for customer. **Note:** This API requires a standard end user account to execute.

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchStatsGetUserRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchStatsGetUserRequestAlt]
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

        from_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        from_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        from_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        to_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        to_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        to_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetCustomerUserStatsResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/stats/user",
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
                "fromDate.day": from_date_day,
                "fromDate.month": from_date_month,
                "fromDate.year": from_date_year,
                "toDate.day": to_date_day,
                "toDate.month": to_date_month,
                "toDate.year": to_date_year,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCustomerUserStatsResponse,
                    parse_obj_as(
                        type_=GetCustomerUserStatsResponse,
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

    def cloudsearch_stats_user_searchapplications_get(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchStatsUserSearchapplicationsGetRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchStatsUserSearchapplicationsGetRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        from_date_day: typing.Optional[int] = None,
        from_date_month: typing.Optional[int] = None,
        from_date_year: typing.Optional[int] = None,
        to_date_day: typing.Optional[int] = None,
        to_date_month: typing.Optional[int] = None,
        to_date_year: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetSearchApplicationUserStatsResponse]:
        """
        Get the users statistics for search application. **Note:** This API requires a standard end user account to execute.

        Parameters
        ----------
        name : str
            The resource id of the search application session stats, in the following format: searchapplications/{application_id}

        xgafv : typing.Optional[CloudsearchStatsUserSearchapplicationsGetRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchStatsUserSearchapplicationsGetRequestAlt]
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

        from_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        from_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        from_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        to_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        to_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        to_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetSearchApplicationUserStatsResponse]
            Successful response
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/stats/user/{encode_path_param(name)}",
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
                "fromDate.day": from_date_day,
                "fromDate.month": from_date_month,
                "fromDate.year": from_date_year,
                "toDate.day": to_date_day,
                "toDate.month": to_date_month,
                "toDate.year": to_date_year,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetSearchApplicationUserStatsResponse,
                    parse_obj_as(
                        type_=GetSearchApplicationUserStatsResponse,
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


class AsyncRawStatsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def cloudsearch_stats_get_index(
        self,
        *,
        xgafv: typing.Optional[CloudsearchStatsGetIndexRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchStatsGetIndexRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        from_date_day: typing.Optional[int] = None,
        from_date_month: typing.Optional[int] = None,
        from_date_year: typing.Optional[int] = None,
        to_date_day: typing.Optional[int] = None,
        to_date_month: typing.Optional[int] = None,
        to_date_year: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetCustomerIndexStatsResponse]:
        """
        Gets indexed item statistics aggreggated across all data sources. This API only returns statistics for previous dates; it doesn't return statistics for the current day. **Note:** This API requires a standard end user account to execute.

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchStatsGetIndexRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchStatsGetIndexRequestAlt]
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

        from_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        from_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        from_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        to_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        to_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        to_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetCustomerIndexStatsResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/stats/index",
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
                "fromDate.day": from_date_day,
                "fromDate.month": from_date_month,
                "fromDate.year": from_date_year,
                "toDate.day": to_date_day,
                "toDate.month": to_date_month,
                "toDate.year": to_date_year,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCustomerIndexStatsResponse,
                    parse_obj_as(
                        type_=GetCustomerIndexStatsResponse,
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

    async def cloudsearch_stats_index_datasources_get(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchStatsIndexDatasourcesGetRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchStatsIndexDatasourcesGetRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        from_date_day: typing.Optional[int] = None,
        from_date_month: typing.Optional[int] = None,
        from_date_year: typing.Optional[int] = None,
        to_date_day: typing.Optional[int] = None,
        to_date_month: typing.Optional[int] = None,
        to_date_year: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetDataSourceIndexStatsResponse]:
        """
        Gets indexed item statistics for a single data source. **Note:** This API requires a standard end user account to execute.

        Parameters
        ----------
        name : str
            The resource id of the data source to retrieve statistics for, in the following format: "datasources/{source_id}"

        xgafv : typing.Optional[CloudsearchStatsIndexDatasourcesGetRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchStatsIndexDatasourcesGetRequestAlt]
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

        from_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        from_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        from_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        to_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        to_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        to_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetDataSourceIndexStatsResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/stats/index/{encode_path_param(name)}",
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
                "fromDate.day": from_date_day,
                "fromDate.month": from_date_month,
                "fromDate.year": from_date_year,
                "toDate.day": to_date_day,
                "toDate.month": to_date_month,
                "toDate.year": to_date_year,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetDataSourceIndexStatsResponse,
                    parse_obj_as(
                        type_=GetDataSourceIndexStatsResponse,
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

    async def cloudsearch_stats_get_query(
        self,
        *,
        xgafv: typing.Optional[CloudsearchStatsGetQueryRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchStatsGetQueryRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        from_date_day: typing.Optional[int] = None,
        from_date_month: typing.Optional[int] = None,
        from_date_year: typing.Optional[int] = None,
        to_date_day: typing.Optional[int] = None,
        to_date_month: typing.Optional[int] = None,
        to_date_year: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetCustomerQueryStatsResponse]:
        """
        Get the query statistics for customer. **Note:** This API requires a standard end user account to execute.

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchStatsGetQueryRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchStatsGetQueryRequestAlt]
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

        from_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        from_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        from_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        to_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        to_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        to_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetCustomerQueryStatsResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/stats/query",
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
                "fromDate.day": from_date_day,
                "fromDate.month": from_date_month,
                "fromDate.year": from_date_year,
                "toDate.day": to_date_day,
                "toDate.month": to_date_month,
                "toDate.year": to_date_year,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCustomerQueryStatsResponse,
                    parse_obj_as(
                        type_=GetCustomerQueryStatsResponse,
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

    async def cloudsearch_stats_query_searchapplications_get(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchStatsQuerySearchapplicationsGetRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchStatsQuerySearchapplicationsGetRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        from_date_day: typing.Optional[int] = None,
        from_date_month: typing.Optional[int] = None,
        from_date_year: typing.Optional[int] = None,
        to_date_day: typing.Optional[int] = None,
        to_date_month: typing.Optional[int] = None,
        to_date_year: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetSearchApplicationQueryStatsResponse]:
        """
        Get the query statistics for search application. **Note:** This API requires a standard end user account to execute.

        Parameters
        ----------
        name : str
            The resource id of the search application query stats, in the following format: searchapplications/{application_id}

        xgafv : typing.Optional[CloudsearchStatsQuerySearchapplicationsGetRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchStatsQuerySearchapplicationsGetRequestAlt]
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

        from_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        from_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        from_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        to_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        to_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        to_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetSearchApplicationQueryStatsResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/stats/query/{encode_path_param(name)}",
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
                "fromDate.day": from_date_day,
                "fromDate.month": from_date_month,
                "fromDate.year": from_date_year,
                "toDate.day": to_date_day,
                "toDate.month": to_date_month,
                "toDate.year": to_date_year,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetSearchApplicationQueryStatsResponse,
                    parse_obj_as(
                        type_=GetSearchApplicationQueryStatsResponse,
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

    async def cloudsearch_stats_get_searchapplication(
        self,
        *,
        xgafv: typing.Optional[CloudsearchStatsGetSearchapplicationRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchStatsGetSearchapplicationRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        end_date_day: typing.Optional[int] = None,
        end_date_month: typing.Optional[int] = None,
        end_date_year: typing.Optional[int] = None,
        start_date_day: typing.Optional[int] = None,
        start_date_month: typing.Optional[int] = None,
        start_date_year: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetCustomerSearchApplicationStatsResponse]:
        """
        Get search application stats for customer. **Note:** This API requires a standard end user account to execute.

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchStatsGetSearchapplicationRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchStatsGetSearchapplicationRequestAlt]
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

        end_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        end_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        end_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        start_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        start_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        start_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetCustomerSearchApplicationStatsResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/stats/searchapplication",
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
                "endDate.day": end_date_day,
                "endDate.month": end_date_month,
                "endDate.year": end_date_year,
                "startDate.day": start_date_day,
                "startDate.month": start_date_month,
                "startDate.year": start_date_year,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCustomerSearchApplicationStatsResponse,
                    parse_obj_as(
                        type_=GetCustomerSearchApplicationStatsResponse,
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

    async def cloudsearch_stats_get_session(
        self,
        *,
        xgafv: typing.Optional[CloudsearchStatsGetSessionRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchStatsGetSessionRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        from_date_day: typing.Optional[int] = None,
        from_date_month: typing.Optional[int] = None,
        from_date_year: typing.Optional[int] = None,
        to_date_day: typing.Optional[int] = None,
        to_date_month: typing.Optional[int] = None,
        to_date_year: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetCustomerSessionStatsResponse]:
        """
        Get the # of search sessions, % of successful sessions with a click query statistics for customer. **Note:** This API requires a standard end user account to execute.

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchStatsGetSessionRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchStatsGetSessionRequestAlt]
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

        from_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        from_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        from_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        to_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        to_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        to_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetCustomerSessionStatsResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/stats/session",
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
                "fromDate.day": from_date_day,
                "fromDate.month": from_date_month,
                "fromDate.year": from_date_year,
                "toDate.day": to_date_day,
                "toDate.month": to_date_month,
                "toDate.year": to_date_year,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCustomerSessionStatsResponse,
                    parse_obj_as(
                        type_=GetCustomerSessionStatsResponse,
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

    async def cloudsearch_stats_session_searchapplications_get(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchStatsSessionSearchapplicationsGetRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchStatsSessionSearchapplicationsGetRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        from_date_day: typing.Optional[int] = None,
        from_date_month: typing.Optional[int] = None,
        from_date_year: typing.Optional[int] = None,
        to_date_day: typing.Optional[int] = None,
        to_date_month: typing.Optional[int] = None,
        to_date_year: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetSearchApplicationSessionStatsResponse]:
        """
        Get the # of search sessions, % of successful sessions with a click query statistics for search application. **Note:** This API requires a standard end user account to execute.

        Parameters
        ----------
        name : str
            The resource id of the search application session stats, in the following format: searchapplications/{application_id}

        xgafv : typing.Optional[CloudsearchStatsSessionSearchapplicationsGetRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchStatsSessionSearchapplicationsGetRequestAlt]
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

        from_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        from_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        from_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        to_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        to_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        to_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetSearchApplicationSessionStatsResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/stats/session/{encode_path_param(name)}",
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
                "fromDate.day": from_date_day,
                "fromDate.month": from_date_month,
                "fromDate.year": from_date_year,
                "toDate.day": to_date_day,
                "toDate.month": to_date_month,
                "toDate.year": to_date_year,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetSearchApplicationSessionStatsResponse,
                    parse_obj_as(
                        type_=GetSearchApplicationSessionStatsResponse,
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

    async def cloudsearch_stats_get_user(
        self,
        *,
        xgafv: typing.Optional[CloudsearchStatsGetUserRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchStatsGetUserRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        from_date_day: typing.Optional[int] = None,
        from_date_month: typing.Optional[int] = None,
        from_date_year: typing.Optional[int] = None,
        to_date_day: typing.Optional[int] = None,
        to_date_month: typing.Optional[int] = None,
        to_date_year: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetCustomerUserStatsResponse]:
        """
        Get the users statistics for customer. **Note:** This API requires a standard end user account to execute.

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchStatsGetUserRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchStatsGetUserRequestAlt]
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

        from_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        from_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        from_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        to_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        to_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        to_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetCustomerUserStatsResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/stats/user",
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
                "fromDate.day": from_date_day,
                "fromDate.month": from_date_month,
                "fromDate.year": from_date_year,
                "toDate.day": to_date_day,
                "toDate.month": to_date_month,
                "toDate.year": to_date_year,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCustomerUserStatsResponse,
                    parse_obj_as(
                        type_=GetCustomerUserStatsResponse,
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

    async def cloudsearch_stats_user_searchapplications_get(
        self,
        name: str,
        *,
        xgafv: typing.Optional[CloudsearchStatsUserSearchapplicationsGetRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchStatsUserSearchapplicationsGetRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        from_date_day: typing.Optional[int] = None,
        from_date_month: typing.Optional[int] = None,
        from_date_year: typing.Optional[int] = None,
        to_date_day: typing.Optional[int] = None,
        to_date_month: typing.Optional[int] = None,
        to_date_year: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetSearchApplicationUserStatsResponse]:
        """
        Get the users statistics for search application. **Note:** This API requires a standard end user account to execute.

        Parameters
        ----------
        name : str
            The resource id of the search application session stats, in the following format: searchapplications/{application_id}

        xgafv : typing.Optional[CloudsearchStatsUserSearchapplicationsGetRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchStatsUserSearchapplicationsGetRequestAlt]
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

        from_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        from_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        from_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        to_date_day : typing.Optional[int]
            Day of month. Must be from 1 to 31 and valid for the year and month.

        to_date_month : typing.Optional[int]
            Month of date. Must be from 1 to 12.

        to_date_year : typing.Optional[int]
            Year of date. Must be from 1 to 9999.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetSearchApplicationUserStatsResponse]
            Successful response
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/stats/user/{encode_path_param(name)}",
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
                "fromDate.day": from_date_day,
                "fromDate.month": from_date_month,
                "fromDate.year": from_date_year,
                "toDate.day": to_date_day,
                "toDate.month": to_date_month,
                "toDate.year": to_date_year,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetSearchApplicationUserStatsResponse,
                    parse_obj_as(
                        type_=GetSearchApplicationUserStatsResponse,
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
