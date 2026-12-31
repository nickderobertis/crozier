

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetUserRoleCredentialsRequestSort(enum.StrEnum):
    STATUS = "status"
    CREATED_AT = "createdAt"
    UPDATED_AT = "updatedAt"

    def visit(
        self,
        status: typing.Callable[[], T_Result],
        created_at: typing.Callable[[], T_Result],
        updated_at: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetUserRoleCredentialsRequestSort.STATUS:
            return status()
        if self is GetUserRoleCredentialsRequestSort.CREATED_AT:
            return created_at()
        if self is GetUserRoleCredentialsRequestSort.UPDATED_AT:
            return updated_at()
