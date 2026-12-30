

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PlaceTriggerEventType(enum.StrEnum):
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
        if self is PlaceTriggerEventType.PLACE:
            return place()
        if self is PlaceTriggerEventType.CANCEL:
            return cancel()
        if self is PlaceTriggerEventType.EDIT:
            return edit()
        if self is PlaceTriggerEventType.REJECT:
            return reject()
        if self is PlaceTriggerEventType.EXECUTION:
            return execution()
