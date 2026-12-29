

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetLiftsRequestSortBy(enum.StrEnum):
    NAME = "name"
    CREATED_AT = "created_at"

    def visit(self, name: typing.Callable[[], T_Result], created_at: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetLiftsRequestSortBy.NAME:
            return name()
        if self is GetLiftsRequestSortBy.CREATED_AT:
            return created_at()
