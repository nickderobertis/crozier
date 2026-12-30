

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RichsnippetsDataObjectSource(enum.StrEnum):
    PAGEMAP = "PAGEMAP"
    MICROFORMAT = "MICROFORMAT"
    RDFA = "RDFA"
    METATAGS = "METATAGS"
    SCRAPED = "SCRAPED"
    MICRODATA = "MICRODATA"
    AUTO_THUMBNAIL = "AUTO_THUMBNAIL"
    JSON_LD = "JSON_LD"

    def visit(
        self,
        pagemap: typing.Callable[[], T_Result],
        microformat: typing.Callable[[], T_Result],
        rdfa: typing.Callable[[], T_Result],
        metatags: typing.Callable[[], T_Result],
        scraped: typing.Callable[[], T_Result],
        microdata: typing.Callable[[], T_Result],
        auto_thumbnail: typing.Callable[[], T_Result],
        json_ld: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RichsnippetsDataObjectSource.PAGEMAP:
            return pagemap()
        if self is RichsnippetsDataObjectSource.MICROFORMAT:
            return microformat()
        if self is RichsnippetsDataObjectSource.RDFA:
            return rdfa()
        if self is RichsnippetsDataObjectSource.METATAGS:
            return metatags()
        if self is RichsnippetsDataObjectSource.SCRAPED:
            return scraped()
        if self is RichsnippetsDataObjectSource.MICRODATA:
            return microdata()
        if self is RichsnippetsDataObjectSource.AUTO_THUMBNAIL:
            return auto_thumbnail()
        if self is RichsnippetsDataObjectSource.JSON_LD:
            return json_ld()
