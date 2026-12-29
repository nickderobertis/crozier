

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResponseOutputTextType(enum.StrEnum):
    OUTPUT_TEXT = "output_text"

    def visit(self, output_text: typing.Callable[[], T_Result]) -> T_Result:
        if self is ResponseOutputTextType.OUTPUT_TEXT:
            return output_text()
