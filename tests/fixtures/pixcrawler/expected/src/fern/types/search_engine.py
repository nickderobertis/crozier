

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SearchEngine(enum.StrEnum):
    """
    Supported search engines enumeration.

    Defines all search engines available for image collection
    in the dataset generation process.

    Values:
        GOOGLE: Google Images search
        BING: Bing Images search
        BAIDU: Baidu Images search
        DUCKDUCKGO: DuckDuckGo Images search
    """

    GOOGLE = "google"
    BING = "bing"
    BAIDU = "baidu"
    DUCKDUCKGO = "duckduckgo"

    def visit(
        self,
        google: typing.Callable[[], T_Result],
        bing: typing.Callable[[], T_Result],
        baidu: typing.Callable[[], T_Result],
        duckduckgo: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SearchEngine.GOOGLE:
            return google()
        if self is SearchEngine.BING:
            return bing()
        if self is SearchEngine.BAIDU:
            return baidu()
        if self is SearchEngine.DUCKDUCKGO:
            return duckduckgo()
