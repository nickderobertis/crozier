

from __future__ import annotations

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .blueprint_id import BlueprintId
from .blueprint_installation_job import BlueprintInstallationJob
from .blueprint_job_id import BlueprintJobId
from .bulk_install_status import BulkInstallStatus


class BulkInstallTarget(UniversalBaseModel):
    """
    A single destination of a bulk install. `job` is the hydrated latest child
    install job derived from `job_ids.at(-1)`. Auth tokens are never stored or returned.
    """

    bulk_job_id: typing.Optional[str] = None
    destination_org_id: typing.Optional[str] = None
    destination_blueprint_id: typing.Optional[BlueprintId] = None
    status: typing.Optional[BulkInstallStatus] = None
    job_ids: typing.Optional[typing.List[BlueprintJobId]] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    job: typing.Optional[BlueprintInstallationJob] = pydantic.Field(default=None)
    """
    The hydrated latest child install job (`job_ids.at(-1)`), when present.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(BulkInstallTarget)
