

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantsApiToolChoiceOptionZero(enum.StrEnum):
    """
    `none` means the model will not call any tools and instead generates a message. `auto` means the model can pick between generating a message or calling one or more tools. `required` means the model must call one or more tools before responding to the user.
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
        if self is AssistantsApiToolChoiceOptionZero.NONE:
            return none()
        if self is AssistantsApiToolChoiceOptionZero.AUTO:
            return auto()
        if self is AssistantsApiToolChoiceOptionZero.REQUIRED:
            return required()
