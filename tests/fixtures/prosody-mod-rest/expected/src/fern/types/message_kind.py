

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MessageKind(enum.StrEnum):
    """
    Which kind of stanza
    """

    MESSAGE = "message"

    def visit(self, message: typing.Callable[[], T_Result]) -> T_Result:
        if self is MessageKind.MESSAGE:
            return message()
