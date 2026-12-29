

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunInferenceReviewNamedSchemaVersion(enum.StrEnum):
    V1 = "v1"

    def visit(self, v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is RunInferenceReviewNamedSchemaVersion.V1:
            return v1()
