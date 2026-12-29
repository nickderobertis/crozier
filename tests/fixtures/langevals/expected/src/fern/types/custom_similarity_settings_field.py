

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CustomSimilaritySettingsField(enum.StrEnum):
    INPUT = "input"
    OUTPUT = "output"

    def visit(self, input: typing.Callable[[], T_Result], output: typing.Callable[[], T_Result]) -> T_Result:
        if self is CustomSimilaritySettingsField.INPUT:
            return input()
        if self is CustomSimilaritySettingsField.OUTPUT:
            return output()
