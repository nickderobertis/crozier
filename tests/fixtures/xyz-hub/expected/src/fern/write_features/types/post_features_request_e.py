

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostFeaturesRequestE(enum.StrEnum):
    PATCH = "patch"
    REPLACE = "replace"
    MERGE = "merge"
    DELETE = "delete"
    RETAIN = "retain"
    ERROR = "error"

    def visit(
        self,
        patch: typing.Callable[[], T_Result],
        replace: typing.Callable[[], T_Result],
        merge: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
        retain: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostFeaturesRequestE.PATCH:
            return patch()
        if self is PostFeaturesRequestE.REPLACE:
            return replace()
        if self is PostFeaturesRequestE.MERGE:
            return merge()
        if self is PostFeaturesRequestE.DELETE:
            return delete()
        if self is PostFeaturesRequestE.RETAIN:
            return retain()
        if self is PostFeaturesRequestE.ERROR:
            return error()
