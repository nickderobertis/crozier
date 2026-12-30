

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReviewContextVersion(enum.StrEnum):
    RF_REVIEW_V1 = "rf-review-v1"

    def visit(self, rf_review_v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is ReviewContextVersion.RF_REVIEW_V1:
            return rf_review_v1()
