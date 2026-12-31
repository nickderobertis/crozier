

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CommonBlueprintFieldsDeploymentsItemRestoreDetailsStatus(enum.StrEnum):
    """
    Computed server-side from `(job_id, restore_details.last_restore_job_id, installation_status)`.
    `available` when the deployment is restorable but has no prior
    restore (including pure-create deployments without `snapshot_id`,
    reverted via sweep-only);
    `in_progress` while an install or restore is running on this
    blueprint instance;
    `restored` / `partially_restored` / `restore_failed` reflect the
    terminal status of the job referenced by `last_restore_job_id`;
    `unavailable` means there is no revert action, for example
    malformed deployment rows missing `job_id` or no-change syncs.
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
        if self is CommonBlueprintFieldsDeploymentsItemRestoreDetailsStatus.AVAILABLE:
            return available()
        if self is CommonBlueprintFieldsDeploymentsItemRestoreDetailsStatus.IN_PROGRESS:
            return in_progress()
        if self is CommonBlueprintFieldsDeploymentsItemRestoreDetailsStatus.RESTORED:
            return restored()
        if self is CommonBlueprintFieldsDeploymentsItemRestoreDetailsStatus.PARTIALLY_RESTORED:
            return partially_restored()
        if self is CommonBlueprintFieldsDeploymentsItemRestoreDetailsStatus.RESTORE_FAILED:
            return restore_failed()
        if self is CommonBlueprintFieldsDeploymentsItemRestoreDetailsStatus.UNAVAILABLE:
            return unavailable()
