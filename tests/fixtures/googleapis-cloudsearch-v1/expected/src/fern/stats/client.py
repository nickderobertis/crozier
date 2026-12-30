

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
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
from .raw_client import AsyncRawStatsClient, RawStatsClient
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


class StatsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStatsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStatsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStatsClient
        """
        return self._raw_client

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
    ) -> GetCustomerIndexStatsResponse:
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
        GetCustomerIndexStatsResponse
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.stats.cloudsearch_stats_get_index()
        """
        _response = self._raw_client.cloudsearch_stats_get_index(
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
            from_date_day=from_date_day,
            from_date_month=from_date_month,
            from_date_year=from_date_year,
            to_date_day=to_date_day,
            to_date_month=to_date_month,
            to_date_year=to_date_year,
            request_options=request_options,
        )
        return _response.data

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
    ) -> GetDataSourceIndexStatsResponse:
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
        GetDataSourceIndexStatsResponse
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.stats.cloudsearch_stats_index_datasources_get(
            name="name",
        )
        """
        _response = self._raw_client.cloudsearch_stats_index_datasources_get(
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
            from_date_day=from_date_day,
            from_date_month=from_date_month,
            from_date_year=from_date_year,
            to_date_day=to_date_day,
            to_date_month=to_date_month,
            to_date_year=to_date_year,
            request_options=request_options,
        )
        return _response.data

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
    ) -> GetCustomerQueryStatsResponse:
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
        GetCustomerQueryStatsResponse
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.stats.cloudsearch_stats_get_query()
        """
        _response = self._raw_client.cloudsearch_stats_get_query(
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
            from_date_day=from_date_day,
            from_date_month=from_date_month,
            from_date_year=from_date_year,
            to_date_day=to_date_day,
            to_date_month=to_date_month,
            to_date_year=to_date_year,
            request_options=request_options,
        )
        return _response.data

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
    ) -> GetSearchApplicationQueryStatsResponse:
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
        GetSearchApplicationQueryStatsResponse
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.stats.cloudsearch_stats_query_searchapplications_get(
            name="name",
        )
        """
        _response = self._raw_client.cloudsearch_stats_query_searchapplications_get(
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
            from_date_day=from_date_day,
            from_date_month=from_date_month,
            from_date_year=from_date_year,
            to_date_day=to_date_day,
            to_date_month=to_date_month,
            to_date_year=to_date_year,
            request_options=request_options,
        )
        return _response.data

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
    ) -> GetCustomerSearchApplicationStatsResponse:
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
        GetCustomerSearchApplicationStatsResponse
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.stats.cloudsearch_stats_get_searchapplication()
        """
        _response = self._raw_client.cloudsearch_stats_get_searchapplication(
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
            end_date_day=end_date_day,
            end_date_month=end_date_month,
            end_date_year=end_date_year,
            start_date_day=start_date_day,
            start_date_month=start_date_month,
            start_date_year=start_date_year,
            request_options=request_options,
        )
        return _response.data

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
    ) -> GetCustomerSessionStatsResponse:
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
        GetCustomerSessionStatsResponse
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.stats.cloudsearch_stats_get_session()
        """
        _response = self._raw_client.cloudsearch_stats_get_session(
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
            from_date_day=from_date_day,
            from_date_month=from_date_month,
            from_date_year=from_date_year,
            to_date_day=to_date_day,
            to_date_month=to_date_month,
            to_date_year=to_date_year,
            request_options=request_options,
        )
        return _response.data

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
    ) -> GetSearchApplicationSessionStatsResponse:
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
        GetSearchApplicationSessionStatsResponse
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.stats.cloudsearch_stats_session_searchapplications_get(
            name="name",
        )
        """
        _response = self._raw_client.cloudsearch_stats_session_searchapplications_get(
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
            from_date_day=from_date_day,
            from_date_month=from_date_month,
            from_date_year=from_date_year,
            to_date_day=to_date_day,
            to_date_month=to_date_month,
            to_date_year=to_date_year,
            request_options=request_options,
        )
        return _response.data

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
    ) -> GetCustomerUserStatsResponse:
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
        GetCustomerUserStatsResponse
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.stats.cloudsearch_stats_get_user()
        """
        _response = self._raw_client.cloudsearch_stats_get_user(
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
            from_date_day=from_date_day,
            from_date_month=from_date_month,
            from_date_year=from_date_year,
            to_date_day=to_date_day,
            to_date_month=to_date_month,
            to_date_year=to_date_year,
            request_options=request_options,
        )
        return _response.data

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
    ) -> GetSearchApplicationUserStatsResponse:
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
        GetSearchApplicationUserStatsResponse
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.stats.cloudsearch_stats_user_searchapplications_get(
            name="name",
        )
        """
        _response = self._raw_client.cloudsearch_stats_user_searchapplications_get(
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
            from_date_day=from_date_day,
            from_date_month=from_date_month,
            from_date_year=from_date_year,
            to_date_day=to_date_day,
            to_date_month=to_date_month,
            to_date_year=to_date_year,
            request_options=request_options,
        )
        return _response.data


class AsyncStatsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStatsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStatsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStatsClient
        """
        return self._raw_client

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
    ) -> GetCustomerIndexStatsResponse:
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
        GetCustomerIndexStatsResponse
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.stats.cloudsearch_stats_get_index()


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_stats_get_index(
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
            from_date_day=from_date_day,
            from_date_month=from_date_month,
            from_date_year=from_date_year,
            to_date_day=to_date_day,
            to_date_month=to_date_month,
            to_date_year=to_date_year,
            request_options=request_options,
        )
        return _response.data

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
    ) -> GetDataSourceIndexStatsResponse:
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
        GetDataSourceIndexStatsResponse
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.stats.cloudsearch_stats_index_datasources_get(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_stats_index_datasources_get(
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
            from_date_day=from_date_day,
            from_date_month=from_date_month,
            from_date_year=from_date_year,
            to_date_day=to_date_day,
            to_date_month=to_date_month,
            to_date_year=to_date_year,
            request_options=request_options,
        )
        return _response.data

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
    ) -> GetCustomerQueryStatsResponse:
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
        GetCustomerQueryStatsResponse
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.stats.cloudsearch_stats_get_query()


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_stats_get_query(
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
            from_date_day=from_date_day,
            from_date_month=from_date_month,
            from_date_year=from_date_year,
            to_date_day=to_date_day,
            to_date_month=to_date_month,
            to_date_year=to_date_year,
            request_options=request_options,
        )
        return _response.data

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
    ) -> GetSearchApplicationQueryStatsResponse:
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
        GetSearchApplicationQueryStatsResponse
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.stats.cloudsearch_stats_query_searchapplications_get(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_stats_query_searchapplications_get(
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
            from_date_day=from_date_day,
            from_date_month=from_date_month,
            from_date_year=from_date_year,
            to_date_day=to_date_day,
            to_date_month=to_date_month,
            to_date_year=to_date_year,
            request_options=request_options,
        )
        return _response.data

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
    ) -> GetCustomerSearchApplicationStatsResponse:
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
        GetCustomerSearchApplicationStatsResponse
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.stats.cloudsearch_stats_get_searchapplication()


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_stats_get_searchapplication(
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
            end_date_day=end_date_day,
            end_date_month=end_date_month,
            end_date_year=end_date_year,
            start_date_day=start_date_day,
            start_date_month=start_date_month,
            start_date_year=start_date_year,
            request_options=request_options,
        )
        return _response.data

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
    ) -> GetCustomerSessionStatsResponse:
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
        GetCustomerSessionStatsResponse
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.stats.cloudsearch_stats_get_session()


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_stats_get_session(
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
            from_date_day=from_date_day,
            from_date_month=from_date_month,
            from_date_year=from_date_year,
            to_date_day=to_date_day,
            to_date_month=to_date_month,
            to_date_year=to_date_year,
            request_options=request_options,
        )
        return _response.data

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
    ) -> GetSearchApplicationSessionStatsResponse:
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
        GetSearchApplicationSessionStatsResponse
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.stats.cloudsearch_stats_session_searchapplications_get(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_stats_session_searchapplications_get(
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
            from_date_day=from_date_day,
            from_date_month=from_date_month,
            from_date_year=from_date_year,
            to_date_day=to_date_day,
            to_date_month=to_date_month,
            to_date_year=to_date_year,
            request_options=request_options,
        )
        return _response.data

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
    ) -> GetCustomerUserStatsResponse:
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
        GetCustomerUserStatsResponse
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.stats.cloudsearch_stats_get_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_stats_get_user(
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
            from_date_day=from_date_day,
            from_date_month=from_date_month,
            from_date_year=from_date_year,
            to_date_day=to_date_day,
            to_date_month=to_date_month,
            to_date_year=to_date_year,
            request_options=request_options,
        )
        return _response.data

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
    ) -> GetSearchApplicationUserStatsResponse:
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
        GetSearchApplicationUserStatsResponse
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.stats.cloudsearch_stats_user_searchapplications_get(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_stats_user_searchapplications_get(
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
            from_date_day=from_date_day,
            from_date_month=from_date_month,
            from_date_year=from_date_year,
            to_date_day=to_date_day,
            to_date_month=to_date_month,
            to_date_year=to_date_year,
            request_options=request_options,
        )
        return _response.data
