

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CommonBlueprintFieldsDeploymentsItemRestoreStatus(enum.StrEnum):
    """
    Deprecated. Use `restore_details.status`.
    """

    AVAILABLE = "available"
    IN_PROGRESS = "in_progress"
    RESTORED = "restored"
    PARTIALLY_RESTORED = "partially_restored"
    RESTORE_FAILED = "restore_failed"
    UNAVAILABLE = "unavailable"

    def visit(
        self,
        available: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        restored: typing.Callable[[], T_Result],
        partially_restored: typing.Callable[[], T_Result],
        restore_failed: typing.Callable[[], T_Result],
        unavailable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CommonBlueprintFieldsDeploymentsItemRestoreStatus.AVAILABLE:
            return available()
        if self is CommonBlueprintFieldsDeploymentsItemRestoreStatus.IN_PROGRESS:
            return in_progress()
        if self is CommonBlueprintFieldsDeploymentsItemRestoreStatus.RESTORED:
            return restored()
        if self is CommonBlueprintFieldsDeploymentsItemRestoreStatus.PARTIALLY_RESTORED:
            return partially_restored()
        if self is CommonBlueprintFieldsDeploymentsItemRestoreStatus.RESTORE_FAILED:
            return restore_failed()
        if self is CommonBlueprintFieldsDeploymentsItemRestoreStatus.UNAVAILABLE:
            return unavailable()
