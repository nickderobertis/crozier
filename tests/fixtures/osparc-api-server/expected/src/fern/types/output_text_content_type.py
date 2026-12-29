

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OutputTextContentType(enum.StrEnum):
    OUTPUT_TEXT = "output_text"

    def visit(self, output_text: typing.Callable[[], T_Result]) -> T_Result:
        if self is OutputTextContentType.OUTPUT_TEXT:
            return output_text()
