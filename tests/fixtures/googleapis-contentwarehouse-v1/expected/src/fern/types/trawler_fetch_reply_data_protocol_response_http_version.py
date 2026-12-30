

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrawlerFetchReplyDataProtocolResponseHttpVersion(enum.StrEnum):
    """
    DEPRECATED, see field 113. Stores the HTTP version we used in the final hop.
    """

    HTTP11 = "HTTP_11"
    HTTP10 = "HTTP_10"
    HTTP09 = "HTTP_09"
    HTTP2 = "HTTP_2"
    HTTP_AUTO = "HTTP_AUTO"
    FIRST_VERSION = "FIRST_VERSION"
    NUM_VERSIONS = "NUM_VERSIONS"

    def visit(
        self,
        http11: typing.Callable[[], T_Result],
        http10: typing.Callable[[], T_Result],
        http09: typing.Callable[[], T_Result],
        http2: typing.Callable[[], T_Result],
        http_auto: typing.Callable[[], T_Result],
        first_version: typing.Callable[[], T_Result],
        num_versions: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrawlerFetchReplyDataProtocolResponseHttpVersion.HTTP11:
            return http11()
        if self is TrawlerFetchReplyDataProtocolResponseHttpVersion.HTTP10:
            return http10()
        if self is TrawlerFetchReplyDataProtocolResponseHttpVersion.HTTP09:
            return http09()
        if self is TrawlerFetchReplyDataProtocolResponseHttpVersion.HTTP2:
            return http2()
        if self is TrawlerFetchReplyDataProtocolResponseHttpVersion.HTTP_AUTO:
            return http_auto()
        if self is TrawlerFetchReplyDataProtocolResponseHttpVersion.FIRST_VERSION:
            return first_version()
        if self is TrawlerFetchReplyDataProtocolResponseHttpVersion.NUM_VERSIONS:
            return num_versions()
