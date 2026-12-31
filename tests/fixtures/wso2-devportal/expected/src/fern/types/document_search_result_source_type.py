

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DocumentSearchResultSourceType(enum.StrEnum):
    INLINE = "INLINE"
    URL = "URL"
    FILE = "FILE"
    MARKDOWN = "MARKDOWN"

    def visit(
        self,
        inline: typing.Callable[[], T_Result],
        url: typing.Callable[[], T_Result],
        file: typing.Callable[[], T_Result],
        markdown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DocumentSearchResultSourceType.INLINE:
            return inline()
        if self is DocumentSearchResultSourceType.URL:
            return url()
        if self is DocumentSearchResultSourceType.FILE:
            return file()
        if self is DocumentSearchResultSourceType.MARKDOWN:
            return markdown()
