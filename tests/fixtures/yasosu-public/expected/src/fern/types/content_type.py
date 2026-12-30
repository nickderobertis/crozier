

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContentType(enum.StrEnum):
    TEXT = "text"
    URL = "url"

    def visit(self, text: typing.Callable[[], T_Result], url: typing.Callable[[], T_Result]) -> T_Result:
        if self is ContentType.TEXT:
            return text()
        if self is ContentType.URL:
            return url()
