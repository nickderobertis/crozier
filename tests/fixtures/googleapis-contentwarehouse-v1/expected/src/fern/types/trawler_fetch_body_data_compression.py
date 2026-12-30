

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrawlerFetchBodyDataCompression(enum.StrEnum):
    NO_COMPRESSION = "NO_COMPRESSION"
    ZLIB_COMPRESSION = "ZLIB_COMPRESSION"
    HTML_DICTIONARY_COMPRESSION = "HTML_DICTIONARY_COMPRESSION"

    def visit(
        self,
        no_compression: typing.Callable[[], T_Result],
        zlib_compression: typing.Callable[[], T_Result],
        html_dictionary_compression: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrawlerFetchBodyDataCompression.NO_COMPRESSION:
            return no_compression()
        if self is TrawlerFetchBodyDataCompression.ZLIB_COMPRESSION:
            return zlib_compression()
        if self is TrawlerFetchBodyDataCompression.HTML_DICTIONARY_COMPRESSION:
            return html_dictionary_compression()
