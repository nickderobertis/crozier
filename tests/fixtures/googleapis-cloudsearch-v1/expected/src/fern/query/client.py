

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions as core_request_options_RequestOptions
from ..types.context_attribute import ContextAttribute
from ..types.data_source_restriction import DataSourceRestriction
from ..types.facet_options import FacetOptions
from ..types.list_query_sources_response import ListQuerySourcesResponse
from ..types.query_interpretation_options import QueryInterpretationOptions
from ..types.remove_activity_response import RemoveActivityResponse
from ..types.request_options import RequestOptions as types_request_options_RequestOptions
from ..types.search_response import SearchResponse
from ..types.sort_options import SortOptions
from ..types.suggest_response import SuggestResponse
from ..types.user_activity import UserActivity
from .raw_client import AsyncRawQueryClient, RawQueryClient
from .types.cloudsearch_query_remove_activity_request_alt import CloudsearchQueryRemoveActivityRequestAlt
from .types.cloudsearch_query_remove_activity_request_xgafv import CloudsearchQueryRemoveActivityRequestXgafv
from .types.cloudsearch_query_search_request_alt import CloudsearchQuerySearchRequestAlt
from .types.cloudsearch_query_search_request_xgafv import CloudsearchQuerySearchRequestXgafv
from .types.cloudsearch_query_sources_list_request_alt import CloudsearchQuerySourcesListRequestAlt
from .types.cloudsearch_query_sources_list_request_xgafv import CloudsearchQuerySourcesListRequestXgafv
from .types.cloudsearch_query_suggest_request_alt import CloudsearchQuerySuggestRequestAlt
from .types.cloudsearch_query_suggest_request_xgafv import CloudsearchQuerySuggestRequestXgafv


OMIT = typing.cast(typing.Any, ...)


class QueryClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawQueryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawQueryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawQueryClient
        """
        return self._raw_client

    def cloudsearch_query_search(
        self,
        *,
        xgafv: typing.Optional[CloudsearchQuerySearchRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchQuerySearchRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        context_attributes: typing.Optional[typing.Sequence[ContextAttribute]] = OMIT,
        data_source_restrictions: typing.Optional[typing.Sequence[DataSourceRestriction]] = OMIT,
        facet_options: typing.Optional[typing.Sequence[FacetOptions]] = OMIT,
        page_size: typing.Optional[int] = OMIT,
        query: typing.Optional[str] = OMIT,
        query_interpretation_options: typing.Optional[QueryInterpretationOptions] = OMIT,
        request_options: typing.Optional[types_request_options_RequestOptions] = OMIT,
        sort_options: typing.Optional[SortOptions] = OMIT,
        start: typing.Optional[int] = OMIT,
        _request_options: typing.Optional[core_request_options_RequestOptions] = None,
    ) -> SearchResponse:
        """
        The Cloud Search Query API provides the search method, which returns the most relevant results from a user query. The results can come from Google Workspace apps, such as Gmail or Google Drive, or they can come from data that you have indexed from a third party. **Note:** This API requires a standard end user account to execute. A service account can't perform Query API requests directly; to use a service account to perform queries, set up [Google Workspace domain-wide delegation of authority](https://developers.google.com/cloud-search/docs/guides/delegation/).

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchQuerySearchRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchQuerySearchRequestAlt]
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

        context_attributes : typing.Optional[typing.Sequence[ContextAttribute]]
            Context attributes for the request which will be used to adjust ranking of search results. The maximum number of elements is 10.

        data_source_restrictions : typing.Optional[typing.Sequence[DataSourceRestriction]]
            The sources to use for querying. If not specified, all data sources from the current search application are used.

        facet_options : typing.Optional[typing.Sequence[FacetOptions]]

        page_size : typing.Optional[int]
            Maximum number of search results to return in one page. Valid values are between 1 and 100, inclusive. Default value is 10. Minimum value is 50 when results beyond 2000 are requested.

        query : typing.Optional[str]
            The raw query string. See supported search operators in the [Narrow your search with operators](https://support.google.com/cloudsearch/answer/6172299)

        query_interpretation_options : typing.Optional[QueryInterpretationOptions]
            Options to interpret the user query.

        request_options : typing.Optional[types_request_options_RequestOptions]
            Request options, such as the search application and user timezone.

        sort_options : typing.Optional[SortOptions]
            The options for sorting the search results

        start : typing.Optional[int]
            Starting index of the results.

        _request_options : typing.Optional[core_request_options_RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SearchResponse
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.query.cloudsearch_query_search()
        """
        _response = self._raw_client.cloudsearch_query_search(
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
            context_attributes=context_attributes,
            data_source_restrictions=data_source_restrictions,
            facet_options=facet_options,
            page_size=page_size,
            query=query,
            query_interpretation_options=query_interpretation_options,
            request_options=request_options,
            sort_options=sort_options,
            start=start,
            _request_options=_request_options,
        )
        return _response.data

    def cloudsearch_query_sources_list(
        self,
        *,
        xgafv: typing.Optional[CloudsearchQuerySourcesListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchQuerySourcesListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        page_token: typing.Optional[str] = None,
        request_options_debug_options_enable_debugging: typing.Optional[bool] = None,
        request_options_language_code: typing.Optional[str] = None,
        request_options_search_application_id: typing.Optional[str] = None,
        request_options_time_zone: typing.Optional[str] = None,
        request_options: typing.Optional[core_request_options_RequestOptions] = None,
    ) -> ListQuerySourcesResponse:
        """
        Returns list of sources that user can use for Search and Suggest APIs. **Note:** This API requires a standard end user account to execute. A service account can't perform Query API requests directly; to use a service account to perform queries, set up [Google Workspace domain-wide delegation of authority](https://developers.google.com/cloud-search/docs/guides/delegation/).

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchQuerySourcesListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchQuerySourcesListRequestAlt]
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

        page_token : typing.Optional[str]
            Number of sources to return in the response.

        request_options_debug_options_enable_debugging : typing.Optional[bool]
            If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.

        request_options_language_code : typing.Optional[str]
            The BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. For translations. Set this field using the language set in browser or for the page. In the event that the user's language preference is known, set this field to the known user language. When specified, the documents in search results are biased towards the specified language. The Suggest API uses this field as a hint to make better third-party autocomplete predictions.

        request_options_search_application_id : typing.Optional[str]
            The ID generated when you create a search application using the [admin console](https://support.google.com/a/answer/9043922).

        request_options_time_zone : typing.Optional[str]
            Current user's time zone id, such as "America/Los_Angeles" or "Australia/Sydney". These IDs are defined by [Unicode Common Locale Data Repository (CLDR)](http://cldr.unicode.org/) project, and currently available in the file [timezone.xml](http://unicode.org/repos/cldr/trunk/common/bcp47/timezone.xml). This field is used to correctly interpret date and time queries. If this field is not specified, the default time zone (UTC) is used.

        request_options : typing.Optional[core_request_options_RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListQuerySourcesResponse
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.query.cloudsearch_query_sources_list()
        """
        _response = self._raw_client.cloudsearch_query_sources_list(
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
            page_token=page_token,
            request_options_debug_options_enable_debugging=request_options_debug_options_enable_debugging,
            request_options_language_code=request_options_language_code,
            request_options_search_application_id=request_options_search_application_id,
            request_options_time_zone=request_options_time_zone,
            request_options=request_options,
        )
        return _response.data

    def cloudsearch_query_suggest(
        self,
        *,
        xgafv: typing.Optional[CloudsearchQuerySuggestRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchQuerySuggestRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        data_source_restrictions: typing.Optional[typing.Sequence[DataSourceRestriction]] = OMIT,
        query: typing.Optional[str] = OMIT,
        request_options: typing.Optional[types_request_options_RequestOptions] = OMIT,
        _request_options: typing.Optional[core_request_options_RequestOptions] = None,
    ) -> SuggestResponse:
        """
        Provides suggestions for autocompleting the query. **Note:** This API requires a standard end user account to execute. A service account can't perform Query API requests directly; to use a service account to perform queries, set up [Google Workspace domain-wide delegation of authority](https://developers.google.com/cloud-search/docs/guides/delegation/).

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchQuerySuggestRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchQuerySuggestRequestAlt]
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
            The sources to use for suggestions. If not specified, the data sources are taken from the current search application. NOTE: Suggestions are only supported for the following sources: * Third-party data sources * PredefinedSource.PERSON * PredefinedSource.GOOGLE_DRIVE

        query : typing.Optional[str]
            Partial query for which autocomplete suggestions will be shown. For example, if the query is "sea", then the server might return "season", "search", "seagull" and so on.

        request_options : typing.Optional[types_request_options_RequestOptions]
            Request options, such as the search application and user timezone.

        _request_options : typing.Optional[core_request_options_RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SuggestResponse
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.query.cloudsearch_query_suggest()
        """
        _response = self._raw_client.cloudsearch_query_suggest(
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
            data_source_restrictions=data_source_restrictions,
            query=query,
            request_options=request_options,
            _request_options=_request_options,
        )
        return _response.data

    def cloudsearch_query_remove_activity(
        self,
        *,
        xgafv: typing.Optional[CloudsearchQueryRemoveActivityRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchQueryRemoveActivityRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[types_request_options_RequestOptions] = OMIT,
        user_activity: typing.Optional[UserActivity] = OMIT,
        _request_options: typing.Optional[core_request_options_RequestOptions] = None,
    ) -> RemoveActivityResponse:
        """
        Provides functionality to remove logged activity for a user. Currently to be used only for Chat 1p clients **Note:** This API requires a standard end user account to execute. A service account can't perform Remove Activity requests directly; to use a service account to perform queries, set up [Google Workspace domain-wide delegation of authority](https://developers.google.com/cloud-search/docs/guides/delegation/).

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchQueryRemoveActivityRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchQueryRemoveActivityRequestAlt]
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

        request_options : typing.Optional[types_request_options_RequestOptions]
            Request options, such as the search application and clientId.

        user_activity : typing.Optional[UserActivity]
            User Activity containing the data to be deleted.

        _request_options : typing.Optional[core_request_options_RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RemoveActivityResponse
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.query.cloudsearch_query_remove_activity()
        """
        _response = self._raw_client.cloudsearch_query_remove_activity(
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
            request_options=request_options,
            user_activity=user_activity,
            _request_options=_request_options,
        )
        return _response.data


class AsyncQueryClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawQueryClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawQueryClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawQueryClient
        """
        return self._raw_client

    async def cloudsearch_query_search(
        self,
        *,
        xgafv: typing.Optional[CloudsearchQuerySearchRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchQuerySearchRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        context_attributes: typing.Optional[typing.Sequence[ContextAttribute]] = OMIT,
        data_source_restrictions: typing.Optional[typing.Sequence[DataSourceRestriction]] = OMIT,
        facet_options: typing.Optional[typing.Sequence[FacetOptions]] = OMIT,
        page_size: typing.Optional[int] = OMIT,
        query: typing.Optional[str] = OMIT,
        query_interpretation_options: typing.Optional[QueryInterpretationOptions] = OMIT,
        request_options: typing.Optional[types_request_options_RequestOptions] = OMIT,
        sort_options: typing.Optional[SortOptions] = OMIT,
        start: typing.Optional[int] = OMIT,
        _request_options: typing.Optional[core_request_options_RequestOptions] = None,
    ) -> SearchResponse:
        """
        The Cloud Search Query API provides the search method, which returns the most relevant results from a user query. The results can come from Google Workspace apps, such as Gmail or Google Drive, or they can come from data that you have indexed from a third party. **Note:** This API requires a standard end user account to execute. A service account can't perform Query API requests directly; to use a service account to perform queries, set up [Google Workspace domain-wide delegation of authority](https://developers.google.com/cloud-search/docs/guides/delegation/).

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchQuerySearchRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchQuerySearchRequestAlt]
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

        context_attributes : typing.Optional[typing.Sequence[ContextAttribute]]
            Context attributes for the request which will be used to adjust ranking of search results. The maximum number of elements is 10.

        data_source_restrictions : typing.Optional[typing.Sequence[DataSourceRestriction]]
            The sources to use for querying. If not specified, all data sources from the current search application are used.

        facet_options : typing.Optional[typing.Sequence[FacetOptions]]

        page_size : typing.Optional[int]
            Maximum number of search results to return in one page. Valid values are between 1 and 100, inclusive. Default value is 10. Minimum value is 50 when results beyond 2000 are requested.

        query : typing.Optional[str]
            The raw query string. See supported search operators in the [Narrow your search with operators](https://support.google.com/cloudsearch/answer/6172299)

        query_interpretation_options : typing.Optional[QueryInterpretationOptions]
            Options to interpret the user query.

        request_options : typing.Optional[types_request_options_RequestOptions]
            Request options, such as the search application and user timezone.

        sort_options : typing.Optional[SortOptions]
            The options for sorting the search results

        start : typing.Optional[int]
            Starting index of the results.

        _request_options : typing.Optional[core_request_options_RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SearchResponse
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.query.cloudsearch_query_search()


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_query_search(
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
            context_attributes=context_attributes,
            data_source_restrictions=data_source_restrictions,
            facet_options=facet_options,
            page_size=page_size,
            query=query,
            query_interpretation_options=query_interpretation_options,
            request_options=request_options,
            sort_options=sort_options,
            start=start,
            _request_options=_request_options,
        )
        return _response.data

    async def cloudsearch_query_sources_list(
        self,
        *,
        xgafv: typing.Optional[CloudsearchQuerySourcesListRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchQuerySourcesListRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        page_token: typing.Optional[str] = None,
        request_options_debug_options_enable_debugging: typing.Optional[bool] = None,
        request_options_language_code: typing.Optional[str] = None,
        request_options_search_application_id: typing.Optional[str] = None,
        request_options_time_zone: typing.Optional[str] = None,
        request_options: typing.Optional[core_request_options_RequestOptions] = None,
    ) -> ListQuerySourcesResponse:
        """
        Returns list of sources that user can use for Search and Suggest APIs. **Note:** This API requires a standard end user account to execute. A service account can't perform Query API requests directly; to use a service account to perform queries, set up [Google Workspace domain-wide delegation of authority](https://developers.google.com/cloud-search/docs/guides/delegation/).

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchQuerySourcesListRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchQuerySourcesListRequestAlt]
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

        page_token : typing.Optional[str]
            Number of sources to return in the response.

        request_options_debug_options_enable_debugging : typing.Optional[bool]
            If you are asked by Google to help with debugging, set this field. Otherwise, ignore this field.

        request_options_language_code : typing.Optional[str]
            The BCP-47 language code, such as "en-US" or "sr-Latn". For more information, see http://www.unicode.org/reports/tr35/#Unicode_locale_identifier. For translations. Set this field using the language set in browser or for the page. In the event that the user's language preference is known, set this field to the known user language. When specified, the documents in search results are biased towards the specified language. The Suggest API uses this field as a hint to make better third-party autocomplete predictions.

        request_options_search_application_id : typing.Optional[str]
            The ID generated when you create a search application using the [admin console](https://support.google.com/a/answer/9043922).

        request_options_time_zone : typing.Optional[str]
            Current user's time zone id, such as "America/Los_Angeles" or "Australia/Sydney". These IDs are defined by [Unicode Common Locale Data Repository (CLDR)](http://cldr.unicode.org/) project, and currently available in the file [timezone.xml](http://unicode.org/repos/cldr/trunk/common/bcp47/timezone.xml). This field is used to correctly interpret date and time queries. If this field is not specified, the default time zone (UTC) is used.

        request_options : typing.Optional[core_request_options_RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListQuerySourcesResponse
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.query.cloudsearch_query_sources_list()


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_query_sources_list(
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
            page_token=page_token,
            request_options_debug_options_enable_debugging=request_options_debug_options_enable_debugging,
            request_options_language_code=request_options_language_code,
            request_options_search_application_id=request_options_search_application_id,
            request_options_time_zone=request_options_time_zone,
            request_options=request_options,
        )
        return _response.data

    async def cloudsearch_query_suggest(
        self,
        *,
        xgafv: typing.Optional[CloudsearchQuerySuggestRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchQuerySuggestRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        data_source_restrictions: typing.Optional[typing.Sequence[DataSourceRestriction]] = OMIT,
        query: typing.Optional[str] = OMIT,
        request_options: typing.Optional[types_request_options_RequestOptions] = OMIT,
        _request_options: typing.Optional[core_request_options_RequestOptions] = None,
    ) -> SuggestResponse:
        """
        Provides suggestions for autocompleting the query. **Note:** This API requires a standard end user account to execute. A service account can't perform Query API requests directly; to use a service account to perform queries, set up [Google Workspace domain-wide delegation of authority](https://developers.google.com/cloud-search/docs/guides/delegation/).

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchQuerySuggestRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchQuerySuggestRequestAlt]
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
            The sources to use for suggestions. If not specified, the data sources are taken from the current search application. NOTE: Suggestions are only supported for the following sources: * Third-party data sources * PredefinedSource.PERSON * PredefinedSource.GOOGLE_DRIVE

        query : typing.Optional[str]
            Partial query for which autocomplete suggestions will be shown. For example, if the query is "sea", then the server might return "season", "search", "seagull" and so on.

        request_options : typing.Optional[types_request_options_RequestOptions]
            Request options, such as the search application and user timezone.

        _request_options : typing.Optional[core_request_options_RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SuggestResponse
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.query.cloudsearch_query_suggest()


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_query_suggest(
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
            data_source_restrictions=data_source_restrictions,
            query=query,
            request_options=request_options,
            _request_options=_request_options,
        )
        return _response.data

    async def cloudsearch_query_remove_activity(
        self,
        *,
        xgafv: typing.Optional[CloudsearchQueryRemoveActivityRequestXgafv] = None,
        access_token: typing.Optional[str] = None,
        alt: typing.Optional[CloudsearchQueryRemoveActivityRequestAlt] = None,
        callback: typing.Optional[str] = None,
        fields: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        oauth_token: typing.Optional[str] = None,
        pretty_print: typing.Optional[bool] = None,
        quota_user: typing.Optional[str] = None,
        upload_protocol: typing.Optional[str] = None,
        upload_type: typing.Optional[str] = None,
        request_options: typing.Optional[types_request_options_RequestOptions] = OMIT,
        user_activity: typing.Optional[UserActivity] = OMIT,
        _request_options: typing.Optional[core_request_options_RequestOptions] = None,
    ) -> RemoveActivityResponse:
        """
        Provides functionality to remove logged activity for a user. Currently to be used only for Chat 1p clients **Note:** This API requires a standard end user account to execute. A service account can't perform Remove Activity requests directly; to use a service account to perform queries, set up [Google Workspace domain-wide delegation of authority](https://developers.google.com/cloud-search/docs/guides/delegation/).

        Parameters
        ----------
        xgafv : typing.Optional[CloudsearchQueryRemoveActivityRequestXgafv]
            V1 error format.

        access_token : typing.Optional[str]
            OAuth access token.

        alt : typing.Optional[CloudsearchQueryRemoveActivityRequestAlt]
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

        request_options : typing.Optional[types_request_options_RequestOptions]
            Request options, such as the search application and clientId.

        user_activity : typing.Optional[UserActivity]
            User Activity containing the data to be deleted.

        _request_options : typing.Optional[core_request_options_RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RemoveActivityResponse
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.query.cloudsearch_query_remove_activity()


        asyncio.run(main())
        """
        _response = await self._raw_client.cloudsearch_query_remove_activity(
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
            request_options=request_options,
            user_activity=user_activity,
            _request_options=_request_options,
        )
        return _response.data
