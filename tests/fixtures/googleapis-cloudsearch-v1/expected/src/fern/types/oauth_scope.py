

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OauthScope(enum.StrEnum):
    HTTPS_WWW_GOOGLEAPIS_COM_AUTH_CLOUD_SEARCH = "https://www.googleapis.com/auth/cloud_search"
    """
    Index and serve your organization's data with Cloud Search
    """

    HTTPS_WWW_GOOGLEAPIS_COM_AUTH_CLOUD_SEARCH_DEBUG = "https://www.googleapis.com/auth/cloud_search.debug"
    """
    Index and serve your organization's data with Cloud Search
    """

    HTTPS_WWW_GOOGLEAPIS_COM_AUTH_CLOUD_SEARCH_INDEXING = "https://www.googleapis.com/auth/cloud_search.indexing"
    """
    Index and serve your organization's data with Cloud Search
    """

    HTTPS_WWW_GOOGLEAPIS_COM_AUTH_CLOUD_SEARCH_QUERY = "https://www.googleapis.com/auth/cloud_search.query"
    """
    Search your organization's data in the Cloud Search index
    """

    HTTPS_WWW_GOOGLEAPIS_COM_AUTH_CLOUD_SEARCH_SETTINGS = "https://www.googleapis.com/auth/cloud_search.settings"
    """
    Index and serve your organization's data with Cloud Search
    """

    HTTPS_WWW_GOOGLEAPIS_COM_AUTH_CLOUD_SEARCH_SETTINGS_INDEXING = (
        "https://www.googleapis.com/auth/cloud_search.settings.indexing"
    )
    """
    Index and serve your organization's data with Cloud Search
    """

    HTTPS_WWW_GOOGLEAPIS_COM_AUTH_CLOUD_SEARCH_SETTINGS_QUERY = (
        "https://www.googleapis.com/auth/cloud_search.settings.query"
    )
    """
    Index and serve your organization's data with Cloud Search
    """

    HTTPS_WWW_GOOGLEAPIS_COM_AUTH_CLOUD_SEARCH_STATS = "https://www.googleapis.com/auth/cloud_search.stats"
    """
    Index and serve your organization's data with Cloud Search
    """

    HTTPS_WWW_GOOGLEAPIS_COM_AUTH_CLOUD_SEARCH_STATS_INDEXING = (
        "https://www.googleapis.com/auth/cloud_search.stats.indexing"
    )
    """
    Index and serve your organization's data with Cloud Search
    """

    def visit(
        self,
        https_www_googleapis_com_auth_cloud_search: typing.Callable[[], T_Result],
        https_www_googleapis_com_auth_cloud_search_debug: typing.Callable[[], T_Result],
        https_www_googleapis_com_auth_cloud_search_indexing: typing.Callable[[], T_Result],
        https_www_googleapis_com_auth_cloud_search_query: typing.Callable[[], T_Result],
        https_www_googleapis_com_auth_cloud_search_settings: typing.Callable[[], T_Result],
        https_www_googleapis_com_auth_cloud_search_settings_indexing: typing.Callable[[], T_Result],
        https_www_googleapis_com_auth_cloud_search_settings_query: typing.Callable[[], T_Result],
        https_www_googleapis_com_auth_cloud_search_stats: typing.Callable[[], T_Result],
        https_www_googleapis_com_auth_cloud_search_stats_indexing: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OauthScope.HTTPS_WWW_GOOGLEAPIS_COM_AUTH_CLOUD_SEARCH:
            return https_www_googleapis_com_auth_cloud_search()
        if self is OauthScope.HTTPS_WWW_GOOGLEAPIS_COM_AUTH_CLOUD_SEARCH_DEBUG:
            return https_www_googleapis_com_auth_cloud_search_debug()
        if self is OauthScope.HTTPS_WWW_GOOGLEAPIS_COM_AUTH_CLOUD_SEARCH_INDEXING:
            return https_www_googleapis_com_auth_cloud_search_indexing()
        if self is OauthScope.HTTPS_WWW_GOOGLEAPIS_COM_AUTH_CLOUD_SEARCH_QUERY:
            return https_www_googleapis_com_auth_cloud_search_query()
        if self is OauthScope.HTTPS_WWW_GOOGLEAPIS_COM_AUTH_CLOUD_SEARCH_SETTINGS:
            return https_www_googleapis_com_auth_cloud_search_settings()
        if self is OauthScope.HTTPS_WWW_GOOGLEAPIS_COM_AUTH_CLOUD_SEARCH_SETTINGS_INDEXING:
            return https_www_googleapis_com_auth_cloud_search_settings_indexing()
        if self is OauthScope.HTTPS_WWW_GOOGLEAPIS_COM_AUTH_CLOUD_SEARCH_SETTINGS_QUERY:
            return https_www_googleapis_com_auth_cloud_search_settings_query()
        if self is OauthScope.HTTPS_WWW_GOOGLEAPIS_COM_AUTH_CLOUD_SEARCH_STATS:
            return https_www_googleapis_com_auth_cloud_search_stats()
        if self is OauthScope.HTTPS_WWW_GOOGLEAPIS_COM_AUTH_CLOUD_SEARCH_STATS_INDEXING:
            return https_www_googleapis_com_auth_cloud_search_stats_indexing()
