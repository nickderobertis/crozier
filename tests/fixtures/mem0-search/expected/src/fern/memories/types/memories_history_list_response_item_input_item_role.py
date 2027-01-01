

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class MemoriesHistoryListResponseItemInputItemRole(enum.StrEnum):
    """
    The role of the speaker in the conversation
    """

    USER = "user"
    ASSISTANT = "assistant"

    def visit(self, user: typing.Callable[[], T_Result], assistant: typing.Callable[[], T_Result]) -> T_Result:
        if self is MemoriesHistoryListResponseItemInputItemRole.USER:
            return user()
        if self is MemoriesHistoryListResponseItemInputItemRole.ASSISTANT:
            return assistant()
