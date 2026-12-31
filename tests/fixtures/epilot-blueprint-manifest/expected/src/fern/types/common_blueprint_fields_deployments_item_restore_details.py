

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .common_blueprint_fields_deployments_item_restore_details_last_restored_by import (
    CommonBlueprintFieldsDeploymentsItemRestoreDetailsLastRestoredBy,
)
from .common_blueprint_fields_deployments_item_restore_details_resource_impact_summary import (
    CommonBlueprintFieldsDeploymentsItemRestoreDetailsResourceImpactSummary,
)
from .common_blueprint_fields_deployments_item_restore_details_status import (
    CommonBlueprintFieldsDeploymentsItemRestoreDetailsStatus,
)


class CommonBlueprintFieldsDeploymentsItemRestoreDetails(UniversalBaseModel):
    """
    Restore lifecycle metadata for this deployment.
    """

    has_revertible_changes: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether this sync changed destination resources in a way that can
    be reverted. `false` means the sync completed without create,
    update, internal-update, or delete impacts, so there is no revert
    action to offer.
    """

    resource_impact_summary: typing.Optional[
        CommonBlueprintFieldsDeploymentsItemRestoreDetailsResourceImpactSummary
    ] = pydantic.Field(default=None)
    """
    Counts of resource impact values from the V3 apply result.
    """

    last_restore_job_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    BlueprintInstallationJob id of the most recent restore that ran
    against this deployment. Used by the FE to keep the restore-status
    badge visible across page reloads. Frontends poll this job to
    render the latest restore outcome.
    """

    last_restore_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp of the most recent restore that ran against this
    deployment. Stamped when the restore sweep finishes. Used by the
    FE to show when a sync was reverted.
    """

    last_restored_by: typing.Optional[CommonBlueprintFieldsDeploymentsItemRestoreDetailsLastRestoredBy] = (
        pydantic.Field(default=None)
    )
    """
    Identity of the caller who triggered the most recent restore.
    Stamped when the restore sweep finishes. Used by the FE to show
    who reverted a sync.
    """

    status: typing.Optional[CommonBlueprintFieldsDeploymentsItemRestoreDetailsStatus] = pydantic.Field(default=None)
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

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
