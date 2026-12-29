

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventBashInteractiveAskedType(enum.StrEnum):
    BASH_INTERACTIVE_ASKED = "bash.interactive.asked"

    def visit(self, bash_interactive_asked: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventBashInteractiveAskedType.BASH_INTERACTIVE_ASKED:
            return bash_interactive_asked()
