

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventBashInteractiveRepliedType(enum.StrEnum):
    BASH_INTERACTIVE_REPLIED = "bash.interactive.replied"

    def visit(self, bash_interactive_replied: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventBashInteractiveRepliedType.BASH_INTERACTIVE_REPLIED:
            return bash_interactive_replied()
