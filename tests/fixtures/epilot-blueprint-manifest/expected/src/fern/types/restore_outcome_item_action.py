

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RestoreOutcomeItemAction(enum.StrEnum):
    """
    On `restore-preview`: the action the restore would take.
    On `restore_result`: the action that was applied.
    `failed` only appears on `restore_result`.
    """

    RESTORE = "restore"
    DELETE = "delete"
    SKIP = "skip"
    FAILED = "failed"

    def visit(
        self,
        restore: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
        skip: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RestoreOutcomeItemAction.RESTORE:
            return restore()
        if self is RestoreOutcomeItemAction.DELETE:
            return delete()
        if self is RestoreOutcomeItemAction.SKIP:
            return skip()
        if self is RestoreOutcomeItemAction.FAILED:
            return failed()
