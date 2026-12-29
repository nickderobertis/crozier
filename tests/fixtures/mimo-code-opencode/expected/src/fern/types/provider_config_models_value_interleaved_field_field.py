

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProviderConfigModelsValueInterleavedFieldField(enum.StrEnum):
    REASONING = "reasoning"
    REASONING_CONTENT = "reasoning_content"
    REASONING_DETAILS = "reasoning_details"

    def visit(
        self,
        reasoning: typing.Callable[[], T_Result],
        reasoning_content: typing.Callable[[], T_Result],
        reasoning_details: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProviderConfigModelsValueInterleavedFieldField.REASONING:
            return reasoning()
        if self is ProviderConfigModelsValueInterleavedFieldField.REASONING_CONTENT:
            return reasoning_content()
        if self is ProviderConfigModelsValueInterleavedFieldField.REASONING_DETAILS:
            return reasoning_details()
