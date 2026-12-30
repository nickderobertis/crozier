

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextTransferState(enum.StrEnum):
    """
    If present, it represents the state of transferring the user context to another application instance.
    """

    NOT_TRANSFERRED = "NOT_TRANSFERRED"
    USER_CONTEXT_TRANSFER_COMPLETED = "USER_CONTEXT_TRANSFER_COMPLETED"

    def visit(
        self,
        not_transferred: typing.Callable[[], T_Result],
        user_context_transfer_completed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContextTransferState.NOT_TRANSFERRED:
            return not_transferred()
        if self is ContextTransferState.USER_CONTEXT_TRANSFER_COMPLETED:
            return user_context_transfer_completed()
