

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OnFeatureExists(enum.StrEnum):
    MERGE = "merge"
    PATCH = "patch"
    REPLACE = "replace"
    DELETE = "delete"
    RETAIN = "retain"
    ERROR = "error"

    def visit(
        self,
        merge: typing.Callable[[], T_Result],
        patch: typing.Callable[[], T_Result],
        replace: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
        retain: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OnFeatureExists.MERGE:
            return merge()
        if self is OnFeatureExists.PATCH:
            return patch()
        if self is OnFeatureExists.REPLACE:
            return replace()
        if self is OnFeatureExists.DELETE:
            return delete()
        if self is OnFeatureExists.RETAIN:
            return retain()
        if self is OnFeatureExists.ERROR:
            return error()
