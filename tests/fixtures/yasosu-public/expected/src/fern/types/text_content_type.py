

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TextContentType(enum.StrEnum):
    PLAIN_TEXT = "plainText"
    CODE = "code"
    MARKDOWN = "markdown"

    def visit(
        self,
        plain_text: typing.Callable[[], T_Result],
        code: typing.Callable[[], T_Result],
        markdown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TextContentType.PLAIN_TEXT:
            return plain_text()
        if self is TextContentType.CODE:
            return code()
        if self is TextContentType.MARKDOWN:
            return markdown()
