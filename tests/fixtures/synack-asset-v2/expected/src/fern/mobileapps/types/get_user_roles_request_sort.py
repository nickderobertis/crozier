

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetUserRolesRequestSort(enum.StrEnum):
    NAME = "name"
    SCANNABLE = "scannable"
    CREATED_AT = "createdAt"
    UPDATED_AT = "updatedAt"

    def visit(
        self,
        name: typing.Callable[[], T_Result],
        scannable: typing.Callable[[], T_Result],
        created_at: typing.Callable[[], T_Result],
        updated_at: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetUserRolesRequestSort.NAME:
            return name()
        if self is GetUserRolesRequestSort.SCANNABLE:
            return scannable()
        if self is GetUserRolesRequestSort.CREATED_AT:
            return created_at()
        if self is GetUserRolesRequestSort.UPDATED_AT:
            return updated_at()
