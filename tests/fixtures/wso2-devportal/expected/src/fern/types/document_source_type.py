

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DocumentSourceType(enum.StrEnum):
    INLINE = "INLINE"
    MARKDOWN = "MARKDOWN"
    URL = "URL"
    FILE = "FILE"

    def visit(
        self,
        inline: typing.Callable[[], T_Result],
        markdown: typing.Callable[[], T_Result],
        url: typing.Callable[[], T_Result],
        file: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DocumentSourceType.INLINE:
            return inline()
        if self is DocumentSourceType.MARKDOWN:
            return markdown()
        if self is DocumentSourceType.URL:
            return url()
        if self is DocumentSourceType.FILE:
            return file()
