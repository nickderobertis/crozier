

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetDaysRequestSortBy(enum.StrEnum):
    NAME = "name"
    CREATED_AT = "created_at"

    def visit(self, name: typing.Callable[[], T_Result], created_at: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetDaysRequestSortBy.NAME:
            return name()
        if self is GetDaysRequestSortBy.CREATED_AT:
            return created_at()
