

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttributeValueTarget(enum.StrEnum):
    PATH_VARIABLE = "pathVariable"
    REQUEST_PARAMETER = "requestParameter"
    BODY = "body"
    FILTER = "filter"

    def visit(
        self,
        path_variable: typing.Callable[[], T_Result],
        request_parameter: typing.Callable[[], T_Result],
        body: typing.Callable[[], T_Result],
        filter: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AttributeValueTarget.PATH_VARIABLE:
            return path_variable()
        if self is AttributeValueTarget.REQUEST_PARAMETER:
            return request_parameter()
        if self is AttributeValueTarget.BODY:
            return body()
        if self is AttributeValueTarget.FILTER:
            return filter()
