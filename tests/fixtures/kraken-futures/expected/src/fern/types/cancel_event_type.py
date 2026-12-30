

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CancelEventType(enum.StrEnum):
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
        if self is CancelEventType.PLACE:
            return place()
        if self is CancelEventType.CANCEL:
            return cancel()
        if self is CancelEventType.EDIT:
            return edit()
        if self is CancelEventType.REJECT:
            return reject()
        if self is CancelEventType.EXECUTION:
            return execution()
