

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiNotesRequestFilter(enum.StrEnum):
    ALL = "all"
    ARCHIVED = "archived"
    TRASHED = "trashed"

    def visit(
        self,
        all_: typing.Callable[[], T_Result],
        archived: typing.Callable[[], T_Result],
        trashed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiNotesRequestFilter.ALL:
            return all_()
        if self is GetApiNotesRequestFilter.ARCHIVED:
            return archived()
        if self is GetApiNotesRequestFilter.TRASHED:
            return trashed()
