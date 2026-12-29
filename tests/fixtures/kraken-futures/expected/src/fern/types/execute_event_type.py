

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExecuteEventType(enum.StrEnum):
    """
    The type of the API order event. Always "execution".
    """

    PLACE = "place"
    CANCEL = "cancel"
    EDIT = "edit"
    REJECT = "reject"
    EXECUTION = "execution"

    def visit(
        self,
        place: typing.Callable[[], T_Result],
        cancel: typing.Callable[[], T_Result],
        edit: typing.Callable[[], T_Result],
        reject: typing.Callable[[], T_Result],
        execution: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExecuteEventType.PLACE:
            return place()
        if self is ExecuteEventType.CANCEL:
            return cancel()
        if self is ExecuteEventType.EDIT:
            return edit()
        if self is ExecuteEventType.REJECT:
            return reject()
        if self is ExecuteEventType.EXECUTION:
            return execution()
