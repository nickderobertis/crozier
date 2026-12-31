

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RetiredWorkspaceExportMigrationDisabledError(enum.StrEnum):
    MIGRATION_DISABLED = "MIGRATION_DISABLED"

    def visit(self, migration_disabled: typing.Callable[[], T_Result]) -> T_Result:
        if self is RetiredWorkspaceExportMigrationDisabledError.MIGRATION_DISABLED:
            return migration_disabled()
