

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ItemContentContentFormat(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    HTML = "HTML"
    TEXT = "TEXT"
    RAW = "RAW"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        html: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
        raw: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ItemContentContentFormat.UNSPECIFIED:
            return unspecified()
        if self is ItemContentContentFormat.HTML:
            return html()
        if self is ItemContentContentFormat.TEXT:
            return text()
        if self is ItemContentContentFormat.RAW:
            return raw()
