

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .blueprint_id import BlueprintId
from .blueprint_restore_job_status import BlueprintRestoreJobStatus
from .blueprint_restore_job_sync_engine import BlueprintRestoreJobSyncEngine
from .common_blueprint_job_fields import CommonBlueprintJobFields
from .restore_outcome import RestoreOutcome


class BlueprintRestoreJob(CommonBlueprintJobFields):
    destination_blueprint_id: typing.Optional[BlueprintId] = None
    destination_org_id: typing.Optional[str] = None
    install_job_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The install job whose deployment is being reverted. Maps back
    to the entry in `Blueprint.deployments[]`.
    """

    snapshot_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The snapshot driving Phase 1 of the restore. Null for sweep-only
    restores (pure-create deployments with no captured manifest).
    """

    sync_engine: typing.Optional[BlueprintRestoreJobSyncEngine] = None
    status: typing.Optional[BlueprintRestoreJobStatus] = None
    restore_result: typing.Optional[RestoreOutcome] = pydantic.Field(default=None)
    """
    Absent while the job is still IN_PROGRESS.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
