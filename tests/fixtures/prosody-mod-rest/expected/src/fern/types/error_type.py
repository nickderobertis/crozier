

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ErrorType(enum.StrEnum):
    """
    General category of error
    """

    AUTH = "auth"
    CANCEL = "cancel"
    CONTINUE = "continue"
    MODIFY = "modify"
    WAIT = "wait"

    def visit(
        self,
        auth: typing.Callable[[], T_Result],
        cancel: typing.Callable[[], T_Result],
        continue_: typing.Callable[[], T_Result],
        modify: typing.Callable[[], T_Result],
        wait: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ErrorType.AUTH:
            return auth()
        if self is ErrorType.CANCEL:
            return cancel()
        if self is ErrorType.CONTINUE:
            return continue_()
        if self is ErrorType.MODIFY:
            return modify()
        if self is ErrorType.WAIT:
            return wait()
