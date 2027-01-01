

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ParamFormat(enum.StrEnum):
    TEMPLATE = "Template"
    FORM = "Form"
    BODY = "Body"
    HEADER = "Header"
    QUERY = "Query"

    def visit(
        self,
        template: typing.Callable[[], T_Result],
        form: typing.Callable[[], T_Result],
        body: typing.Callable[[], T_Result],
        header: typing.Callable[[], T_Result],
        query: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ParamFormat.TEMPLATE:
            return template()
        if self is ParamFormat.FORM:
            return form()
        if self is ParamFormat.BODY:
            return body()
        if self is ParamFormat.HEADER:
            return header()
        if self is ParamFormat.QUERY:
            return query()
