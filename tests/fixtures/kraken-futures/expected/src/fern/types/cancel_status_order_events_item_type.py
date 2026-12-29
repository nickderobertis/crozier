

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CancelStatusOrderEventsItemType(enum.StrEnum):
    """
    The type of the order event. Always "cancel".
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
        if self is CancelStatusOrderEventsItemType.PLACE:
            return place()
        if self is CancelStatusOrderEventsItemType.CANCEL:
            return cancel()
        if self is CancelStatusOrderEventsItemType.EDIT:
            return edit()
        if self is CancelStatusOrderEventsItemType.REJECT:
            return reject()
        if self is CancelStatusOrderEventsItemType.EXECUTION:
            return execution()
