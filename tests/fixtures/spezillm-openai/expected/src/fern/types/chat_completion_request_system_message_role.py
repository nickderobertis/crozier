

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChatCompletionRequestSystemMessageRole(enum.StrEnum):
    """
    The role of the messages author, in this case `system`.
    """

    SYSTEM = "system"

    def visit(self, system: typing.Callable[[], T_Result]) -> T_Result:
        if self is ChatCompletionRequestSystemMessageRole.SYSTEM:
            return system()
