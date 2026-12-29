

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListActionsCachesRequestSort(enum.StrEnum):
    CREATED_AT = "created_at"
    LAST_ACCESSED_AT = "last_accessed_at"
    SIZE_IN_BYTES = "size_in_bytes"

    def visit(
        self,
        created_at: typing.Callable[[], T_Result],
        last_accessed_at: typing.Callable[[], T_Result],
        size_in_bytes: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ListActionsCachesRequestSort.CREATED_AT:
            return created_at()
        if self is ListActionsCachesRequestSort.LAST_ACCESSED_AT:
            return last_accessed_at()
        if self is ListActionsCachesRequestSort.SIZE_IN_BYTES:
            return size_in_bytes()
