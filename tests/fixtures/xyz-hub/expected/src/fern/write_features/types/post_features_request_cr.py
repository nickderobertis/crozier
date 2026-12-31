

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostFeaturesRequestCr(enum.StrEnum):
    ERROR = "error"
    RETAIN = "retain"
    REPLACE = "replace"

    def visit(
        self,
        error: typing.Callable[[], T_Result],
        retain: typing.Callable[[], T_Result],
        replace: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostFeaturesRequestCr.ERROR:
            return error()
        if self is PostFeaturesRequestCr.RETAIN:
            return retain()
        if self is PostFeaturesRequestCr.REPLACE:
            return replace()
