

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LlamaGuardSettingsEvaluate(enum.StrEnum):
    """
    Choose if only the user input, the LLM output, or both should be evaluated. When choosing both, if the LLM replies in a safe manner, the evaluation will be considered safe.
    """

    INPUT = "input"
    OUTPUT = "output"
    BOTH = "both"

    def visit(
        self,
        input: typing.Callable[[], T_Result],
        output: typing.Callable[[], T_Result],
        both: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LlamaGuardSettingsEvaluate.INPUT:
            return input()
        if self is LlamaGuardSettingsEvaluate.OUTPUT:
            return output()
        if self is LlamaGuardSettingsEvaluate.BOTH:
            return both()
