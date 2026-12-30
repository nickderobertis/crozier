

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SitemapSitemapType(enum.StrEnum):
    ORIGINAL = "ORIGINAL"
    EXPANDED = "EXPANDED"
    TABLE_OF_CONTENTS = "TABLE_OF_CONTENTS"
    WEBANSWER = "WEBANSWER"

    def visit(
        self,
        original: typing.Callable[[], T_Result],
        expanded: typing.Callable[[], T_Result],
        table_of_contents: typing.Callable[[], T_Result],
        webanswer: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SitemapSitemapType.ORIGINAL:
            return original()
        if self is SitemapSitemapType.EXPANDED:
            return expanded()
        if self is SitemapSitemapType.TABLE_OF_CONTENTS:
            return table_of_contents()
        if self is SitemapSitemapType.WEBANSWER:
            return webanswer()
