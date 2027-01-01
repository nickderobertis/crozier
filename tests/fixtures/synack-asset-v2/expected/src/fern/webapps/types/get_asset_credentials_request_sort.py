

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetAssetCredentialsRequestSort(enum.StrEnum):
    NAME = "name"
    CREATED_AT = "createdAt"
    UPDATED_AT = "updatedAt"

    def visit(
        self,
        name: typing.Callable[[], T_Result],
        created_at: typing.Callable[[], T_Result],
        updated_at: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetAssetCredentialsRequestSort.NAME:
            return name()
        if self is GetAssetCredentialsRequestSort.CREATED_AT:
            return created_at()
        if self is GetAssetCredentialsRequestSort.UPDATED_AT:
            return updated_at()
