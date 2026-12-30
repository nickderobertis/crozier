

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CustomFieldFieldType(enum.StrEnum):
    TEXT = "text"
    TEXTAREA = "textarea"
    SELECT = "select"
    SELECT2 = "select2"
    SELECT2MULTI = "select2multi"
    DATE = "date"
    DATETIME = "datetime"
    TIME = "time"
    FILEUPLOAD = "fileupload"

    def visit(
        self,
        text: typing.Callable[[], T_Result],
        textarea: typing.Callable[[], T_Result],
        select: typing.Callable[[], T_Result],
        select2: typing.Callable[[], T_Result],
        select2multi: typing.Callable[[], T_Result],
        date: typing.Callable[[], T_Result],
        datetime: typing.Callable[[], T_Result],
        time: typing.Callable[[], T_Result],
        fileupload: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CustomFieldFieldType.TEXT:
            return text()
        if self is CustomFieldFieldType.TEXTAREA:
            return textarea()
        if self is CustomFieldFieldType.SELECT:
            return select()
        if self is CustomFieldFieldType.SELECT2:
            return select2()
        if self is CustomFieldFieldType.SELECT2MULTI:
            return select2multi()
        if self is CustomFieldFieldType.DATE:
            return date()
        if self is CustomFieldFieldType.DATETIME:
            return datetime()
        if self is CustomFieldFieldType.TIME:
            return time()
        if self is CustomFieldFieldType.FILEUPLOAD:
            return fileupload()
