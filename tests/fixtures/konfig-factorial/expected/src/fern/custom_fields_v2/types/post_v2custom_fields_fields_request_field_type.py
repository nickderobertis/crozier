

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostV2CustomFieldsFieldsRequestFieldType(enum.StrEnum):
    TEXT = "text"
    LONG_TEXT = "long_text"
    NUMBER = "number"
    SINGLE_CHOICE = "single_choice"

    def visit(
        self,
        text: typing.Callable[[], T_Result],
        long_text: typing.Callable[[], T_Result],
        number: typing.Callable[[], T_Result],
        single_choice: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostV2CustomFieldsFieldsRequestFieldType.TEXT:
            return text()
        if self is PostV2CustomFieldsFieldsRequestFieldType.LONG_TEXT:
            return long_text()
        if self is PostV2CustomFieldsFieldsRequestFieldType.NUMBER:
            return number()
        if self is PostV2CustomFieldsFieldsRequestFieldType.SINGLE_CHOICE:
            return single_choice()
