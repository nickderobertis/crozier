

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChatCompletionRequestUserMessageRole(enum.StrEnum):
    """
    The role of the messages author, in this case `user`.
    """

    USER = "user"

    def visit(self, user: typing.Callable[[], T_Result]) -> T_Result:
        if self is ChatCompletionRequestUserMessageRole.USER:
            return user()
