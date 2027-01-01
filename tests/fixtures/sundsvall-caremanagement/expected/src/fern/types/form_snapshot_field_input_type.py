

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FormSnapshotFieldInputType(enum.StrEnum):
    """
    The input kind as rendered
    """

    RADIO = "RADIO"
    CHECKBOX = "CHECKBOX"
    SELECT = "SELECT"
    TEXT = "TEXT"
    TEXTAREA = "TEXTAREA"
    NUMBER = "NUMBER"
    DATE = "DATE"
    BOOLEAN_TOGGLE = "BOOLEAN_TOGGLE"
    REPEATING_GROUP = "REPEATING_GROUP"
    STATIC = "STATIC"

    def visit(
        self,
        radio: typing.Callable[[], T_Result],
        checkbox: typing.Callable[[], T_Result],
        select: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
        textarea: typing.Callable[[], T_Result],
        number: typing.Callable[[], T_Result],
        date: typing.Callable[[], T_Result],
        boolean_toggle: typing.Callable[[], T_Result],
        repeating_group: typing.Callable[[], T_Result],
        static: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FormSnapshotFieldInputType.RADIO:
            return radio()
        if self is FormSnapshotFieldInputType.CHECKBOX:
            return checkbox()
        if self is FormSnapshotFieldInputType.SELECT:
            return select()
        if self is FormSnapshotFieldInputType.TEXT:
            return text()
        if self is FormSnapshotFieldInputType.TEXTAREA:
            return textarea()
        if self is FormSnapshotFieldInputType.NUMBER:
            return number()
        if self is FormSnapshotFieldInputType.DATE:
            return date()
        if self is FormSnapshotFieldInputType.BOOLEAN_TOGGLE:
            return boolean_toggle()
        if self is FormSnapshotFieldInputType.REPEATING_GROUP:
            return repeating_group()
        if self is FormSnapshotFieldInputType.STATIC:
            return static()
