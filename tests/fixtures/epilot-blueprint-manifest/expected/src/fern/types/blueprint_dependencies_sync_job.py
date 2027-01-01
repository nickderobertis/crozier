

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .blueprint_dependencies_sync_job_status import BlueprintDependenciesSyncJobStatus
from .blueprint_id import BlueprintId
from .common_blueprint_job_fields import CommonBlueprintJobFields


class BlueprintDependenciesSyncJob(CommonBlueprintJobFields):
    blueprint_id: typing.Optional[BlueprintId] = None
    status: typing.Optional[BlueprintDependenciesSyncJobStatus] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
