

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV1StorageListRequestSortBy(enum.StrEnum):
    NAME = "name"
    CREATED_AT = "created_at"
    UPDATED_AT = "updated_at"
    SIZE = "size"

    def visit(
        self,
        name: typing.Callable[[], T_Result],
        created_at: typing.Callable[[], T_Result],
        updated_at: typing.Callable[[], T_Result],
        size: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiV1StorageListRequestSortBy.NAME:
            return name()
        if self is GetApiV1StorageListRequestSortBy.CREATED_AT:
            return created_at()
        if self is GetApiV1StorageListRequestSortBy.UPDATED_AT:
            return updated_at()
        if self is GetApiV1StorageListRequestSortBy.SIZE:
            return size()
