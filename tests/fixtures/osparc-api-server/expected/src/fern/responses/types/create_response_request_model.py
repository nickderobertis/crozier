

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateResponseRequestModel(enum.StrEnum):
    GPT35TURBO = "gpt-3.5-turbo"
    GPT41NANO = "gpt-4.1-nano"
    GPT4O_MINI = "gpt-4o-mini"
    GPT52 = "gpt-5.2"
    GPT56SOL = "gpt-5.6-sol"

    def visit(
        self,
        gpt35turbo: typing.Callable[[], T_Result],
        gpt41nano: typing.Callable[[], T_Result],
        gpt4o_mini: typing.Callable[[], T_Result],
        gpt52: typing.Callable[[], T_Result],
        gpt56sol: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateResponseRequestModel.GPT35TURBO:
            return gpt35turbo()
        if self is CreateResponseRequestModel.GPT41NANO:
            return gpt41nano()
        if self is CreateResponseRequestModel.GPT4O_MINI:
            return gpt4o_mini()
        if self is CreateResponseRequestModel.GPT52:
            return gpt52()
        if self is CreateResponseRequestModel.GPT56SOL:
            return gpt56sol()
