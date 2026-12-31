

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostFeaturesRequestNe(enum.StrEnum):
    RETAIN = "retain"
    ERROR = "error"
    CREATE = "create"

    def visit(
        self,
        retain: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        create: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostFeaturesRequestNe.RETAIN:
            return retain()
        if self is PostFeaturesRequestNe.ERROR:
            return error()
        if self is PostFeaturesRequestNe.CREATE:
            return create()
