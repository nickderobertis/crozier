

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .blueprint_id import BlueprintId
from .blueprint_installation_job_job_type import BlueprintInstallationJobJobType
from .blueprint_installation_job_options import BlueprintInstallationJobOptions
from .blueprint_installation_job_source_blueprint_type import BlueprintInstallationJobSourceBlueprintType
from .blueprint_installation_job_status import BlueprintInstallationJobStatus
from .blueprint_installation_job_sync_engine import BlueprintInstallationJobSyncEngine
from .common_blueprint_job_fields import CommonBlueprintJobFields
from .v3resource_progress_entry import V3ResourceProgressEntry


class BlueprintInstallationJob(CommonBlueprintJobFields):
    job_type: typing.Optional[BlueprintInstallationJobJobType] = None
    source_blueprint_id: typing.Optional[BlueprintId] = None
    source_blueprint_type: typing.Optional[BlueprintInstallationJobSourceBlueprintType] = None
    source_org_id: typing.Optional[str] = None
    source_blueprint_file: typing.Optional[str] = None
    destination_blueprint_id: typing.Optional[BlueprintId] = None
    destination_org_id: typing.Optional[str] = None
    slug: typing.Optional[str] = pydantic.Field(default=None)
    """
    Blueprint slug for marketplace blueprints
    """

    sync_engine: typing.Optional[BlueprintInstallationJobSyncEngine] = pydantic.Field(default=None)
    """
    Engine used for this install job
    """

    resource_progress: typing.Optional[typing.List[V3ResourceProgressEntry]] = pydantic.Field(default=None)
    """
    Per-resource live status. Populated only for V3 installs.
    """

    options: typing.Optional[BlueprintInstallationJobOptions] = None
    status: typing.Optional[BlueprintInstallationJobStatus] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
