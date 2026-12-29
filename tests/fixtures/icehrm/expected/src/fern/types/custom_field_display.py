

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CustomFieldDisplay(enum.StrEnum):
    FORM = "Form"
    TABLE_AND_FORM = "Table and Form"
    HIDDEN = "Hidden"

    def visit(
        self,
        form: typing.Callable[[], T_Result],
        table_and_form: typing.Callable[[], T_Result],
        hidden: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CustomFieldDisplay.FORM:
            return form()
        if self is CustomFieldDisplay.TABLE_AND_FORM:
            return table_and_form()
        if self is CustomFieldDisplay.HIDDEN:
            return hidden()
