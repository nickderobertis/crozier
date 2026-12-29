

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EditEventType(enum.StrEnum):
    """
    The type of the API order event. Always "place".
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
        if self is EditEventType.PLACE:
            return place()
        if self is EditEventType.CANCEL:
            return cancel()
        if self is EditEventType.EDIT:
            return edit()
        if self is EditEventType.REJECT:
            return reject()
        if self is EditEventType.EXECUTION:
            return execution()
