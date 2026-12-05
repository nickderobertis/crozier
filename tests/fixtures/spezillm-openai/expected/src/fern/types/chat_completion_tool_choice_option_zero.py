

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChatCompletionToolChoiceOptionZero(enum.StrEnum):
    """
    `none` means the model will not call any tool and instead generates a message. `auto` means the model can pick between generating a message or calling one or more tools. `required` means the model must call one or more tools.
    """

    NONE = "none"
    AUTO = "auto"
    REQUIRED = "required"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        auto: typing.Callable[[], T_Result],
        required: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ChatCompletionToolChoiceOptionZero.NONE:
            return none()
        if self is ChatCompletionToolChoiceOptionZero.AUTO:
            return auto()
        if self is ChatCompletionToolChoiceOptionZero.REQUIRED:
            return required()
