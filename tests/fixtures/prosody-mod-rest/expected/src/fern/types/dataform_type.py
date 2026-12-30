

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DataformType(enum.StrEnum):
    FORM = "form"
    SUBMIT = "submit"
    CANCEL = "cancel"
    RESULT = "result"

    def visit(
        self,
        form: typing.Callable[[], T_Result],
        submit: typing.Callable[[], T_Result],
        cancel: typing.Callable[[], T_Result],
        result: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DataformType.FORM:
            return form()
        if self is DataformType.SUBMIT:
            return submit()
        if self is DataformType.CANCEL:
            return cancel()
        if self is DataformType.RESULT:
            return result()
