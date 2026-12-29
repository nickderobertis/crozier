

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrawlerFetchStatusState(enum.StrEnum):
    """
    The State field describes the basic outcome of a fetch (URL_CRAWLED, URL_ROBOTED, URL_ERROR, etc). The value is one of the UrlStatusType enum values from crawler/trawler/trawler_enums.proto Note, there are several combinations of this Status/Reason tuple that could mean that your content is crawled or can be bucketed in a particular type of error. So instead of comparing the enumeration values manually, we suggest to use the predicate functions such as IsContentCrawled() provided in crawler/trawler/public/basictypes.h (see details there).
    """

    URL_CRAWLED = "URL_CRAWLED"
    URL_ERROR = "URL_ERROR"
    URL_ROBOTED = "URL_ROBOTED"
    URL_UNREACHABLE = "URL_UNREACHABLE"
    URL_TIMEOUT = "URL_TIMEOUT"
    URL_REJECTED = "URL_REJECTED"
    URL_NOT_FOLLOWED = "URL_NOT_FOLLOWED"
    NUM_STATE_TYPES = "NUM_STATE_TYPES"

    def visit(
        self,
        url_crawled: typing.Callable[[], T_Result],
        url_error: typing.Callable[[], T_Result],
        url_roboted: typing.Callable[[], T_Result],
        url_unreachable: typing.Callable[[], T_Result],
        url_timeout: typing.Callable[[], T_Result],
        url_rejected: typing.Callable[[], T_Result],
        url_not_followed: typing.Callable[[], T_Result],
        num_state_types: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrawlerFetchStatusState.URL_CRAWLED:
            return url_crawled()
        if self is TrawlerFetchStatusState.URL_ERROR:
            return url_error()
        if self is TrawlerFetchStatusState.URL_ROBOTED:
            return url_roboted()
        if self is TrawlerFetchStatusState.URL_UNREACHABLE:
            return url_unreachable()
        if self is TrawlerFetchStatusState.URL_TIMEOUT:
            return url_timeout()
        if self is TrawlerFetchStatusState.URL_REJECTED:
            return url_rejected()
        if self is TrawlerFetchStatusState.URL_NOT_FOLLOWED:
            return url_not_followed()
        if self is TrawlerFetchStatusState.NUM_STATE_TYPES:
            return num_state_types()
