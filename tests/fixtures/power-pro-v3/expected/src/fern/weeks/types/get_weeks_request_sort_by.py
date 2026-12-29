

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetWeeksRequestSortBy(enum.StrEnum):
    WEEK_NUMBER = "week_number"
    CREATED_AT = "created_at"

    def visit(self, week_number: typing.Callable[[], T_Result], created_at: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetWeeksRequestSortBy.WEEK_NUMBER:
            return week_number()
        if self is GetWeeksRequestSortBy.CREATED_AT:
            return created_at()
