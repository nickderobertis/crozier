

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InterceptorType(enum.StrEnum):
    VALIDATION = "validation"
    MUTATION = "mutation"
    SINK = "sink"

    def visit(
        self,
        validation: typing.Callable[[], T_Result],
        mutation: typing.Callable[[], T_Result],
        sink: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InterceptorType.VALIDATION:
            return validation()
        if self is InterceptorType.MUTATION:
            return mutation()
        if self is InterceptorType.SINK:
            return sink()
