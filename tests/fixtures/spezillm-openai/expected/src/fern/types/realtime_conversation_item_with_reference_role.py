

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeConversationItemWithReferenceRole(enum.StrEnum):
    """
    The role of the message sender (`user`, `assistant`, `system`), only
    applicable for `message` items.
    """

    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"

    def visit(
        self,
        user: typing.Callable[[], T_Result],
        assistant: typing.Callable[[], T_Result],
        system: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RealtimeConversationItemWithReferenceRole.USER:
            return user()
        if self is RealtimeConversationItemWithReferenceRole.ASSISTANT:
            return assistant()
        if self is RealtimeConversationItemWithReferenceRole.SYSTEM:
            return system()
