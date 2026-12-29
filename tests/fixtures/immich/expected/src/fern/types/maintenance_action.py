

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MaintenanceAction(enum.StrEnum):
    """
    Maintenance action
    """

    START = "start"
    END = "end"
    SELECT_DATABASE_RESTORE = "select_database_restore"
    RESTORE_DATABASE = "restore_database"

    def visit(
        self,
        start: typing.Callable[[], T_Result],
        end: typing.Callable[[], T_Result],
        select_database_restore: typing.Callable[[], T_Result],
        restore_database: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MaintenanceAction.START:
            return start()
        if self is MaintenanceAction.END:
            return end()
        if self is MaintenanceAction.SELECT_DATABASE_RESTORE:
            return select_database_restore()
        if self is MaintenanceAction.RESTORE_DATABASE:
            return restore_database()
