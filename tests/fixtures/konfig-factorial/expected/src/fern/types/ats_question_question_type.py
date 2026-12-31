

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AtsQuestionQuestionType(enum.StrEnum):
    FILE = "file"
    SINGLE_CHOICE = "single_choice"
    MULTIPLE_CHOICE = "multiple_choice"
    TEXT = "text"
    LONG_TEXT = "long_text"

    def visit(
        self,
        file: typing.Callable[[], T_Result],
        single_choice: typing.Callable[[], T_Result],
        multiple_choice: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
        long_text: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AtsQuestionQuestionType.FILE:
            return file()
        if self is AtsQuestionQuestionType.SINGLE_CHOICE:
            return single_choice()
        if self is AtsQuestionQuestionType.MULTIPLE_CHOICE:
            return multiple_choice()
        if self is AtsQuestionQuestionType.TEXT:
            return text()
        if self is AtsQuestionQuestionType.LONG_TEXT:
            return long_text()
