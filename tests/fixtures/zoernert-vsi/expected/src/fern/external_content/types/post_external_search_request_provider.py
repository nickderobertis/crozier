

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostExternalSearchRequestProvider(enum.StrEnum):
    """
    Preferred search provider
    """

    GOOGLE = "google"
    BING = "bing"
    DUCKDUCKGO = "duckduckgo"

    def visit(
        self,
        google: typing.Callable[[], T_Result],
        bing: typing.Callable[[], T_Result],
        duckduckgo: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostExternalSearchRequestProvider.GOOGLE:
            return google()
        if self is PostExternalSearchRequestProvider.BING:
            return bing()
        if self is PostExternalSearchRequestProvider.DUCKDUCKGO:
            return duckduckgo()
