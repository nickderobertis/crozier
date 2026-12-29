

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetProgramsRequestSortBy(enum.StrEnum):
    NAME = "name"
    CREATED_AT = "created_at"

    def visit(self, name: typing.Callable[[], T_Result], created_at: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetProgramsRequestSortBy.NAME:
            return name()
        if self is GetProgramsRequestSortBy.CREATED_AT:
            return created_at()
