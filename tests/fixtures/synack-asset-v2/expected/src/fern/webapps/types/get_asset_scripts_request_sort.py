

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetAssetScriptsRequestSort(enum.StrEnum):
    NAME = "name"
    SCRIPT_ROLE = "scriptRole"
    CREATED_AT = "createdAt"
    UPDATED_AT = "updatedAt"

    def visit(
        self,
        name: typing.Callable[[], T_Result],
        script_role: typing.Callable[[], T_Result],
        created_at: typing.Callable[[], T_Result],
        updated_at: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetAssetScriptsRequestSort.NAME:
            return name()
        if self is GetAssetScriptsRequestSort.SCRIPT_ROLE:
            return script_role()
        if self is GetAssetScriptsRequestSort.CREATED_AT:
            return created_at()
        if self is GetAssetScriptsRequestSort.UPDATED_AT:
            return updated_at()
