

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChangeTextOperationV1TextOperationsOperationIdActionPostRequestAction(enum.StrEnum):
    CANCEL = "cancel"
    RETRY = "retry"

    def visit(self, cancel: typing.Callable[[], T_Result], retry: typing.Callable[[], T_Result]) -> T_Result:
        if self is ChangeTextOperationV1TextOperationsOperationIdActionPostRequestAction.CANCEL:
            return cancel()
        if self is ChangeTextOperationV1TextOperationsOperationIdActionPostRequestAction.RETRY:
            return retry()
