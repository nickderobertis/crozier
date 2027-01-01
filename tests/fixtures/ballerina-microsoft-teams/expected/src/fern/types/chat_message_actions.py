

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChatMessageActions(enum.StrEnum):
    REACTION_ADDED = "reactionAdded"
    REACTION_REMOVED = "reactionRemoved"
    ACTION_UNDEFINED = "actionUndefined"
    UNKNOWN_FUTURE_VALUE = "unknownFutureValue"

    def visit(
        self,
        reaction_added: typing.Callable[[], T_Result],
        reaction_removed: typing.Callable[[], T_Result],
        action_undefined: typing.Callable[[], T_Result],
        unknown_future_value: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ChatMessageActions.REACTION_ADDED:
            return reaction_added()
        if self is ChatMessageActions.REACTION_REMOVED:
            return reaction_removed()
        if self is ChatMessageActions.ACTION_UNDEFINED:
            return action_undefined()
        if self is ChatMessageActions.UNKNOWN_FUTURE_VALUE:
            return unknown_future_value()
