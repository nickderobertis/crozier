

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FilteredChatCompletionV2RequestFunctionCallZero(enum.StrEnum):
    NONE = "none"
    AUTO = "auto"

    def visit(self, none: typing.Callable[[], T_Result], auto: typing.Callable[[], T_Result]) -> T_Result:
        if self is FilteredChatCompletionV2RequestFunctionCallZero.NONE:
            return none()
        if self is FilteredChatCompletionV2RequestFunctionCallZero.AUTO:
            return auto()
