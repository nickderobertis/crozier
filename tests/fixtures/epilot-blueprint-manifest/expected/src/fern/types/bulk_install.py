

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .blueprint_id import BlueprintId
from .blueprint_installation_job_options import BlueprintInstallationJobOptions
from .bulk_install_counts import BulkInstallCounts
from .bulk_install_status import BulkInstallStatus


class BulkInstall(UniversalBaseModel):
    """
    Bulk install parent. Never carries target auth tokens.
    """

    bulk_job_id: typing.Optional[str] = None
    source_org_id: typing.Optional[str] = None
    source_blueprint_id: typing.Optional[BlueprintId] = None
    status: typing.Optional[BulkInstallStatus] = None
    target_count: typing.Optional[int] = None
    max_concurrency: typing.Optional[int] = None
    counts: typing.Optional[BulkInstallCounts] = None
    slug: typing.Optional[str] = None
    options: typing.Optional[BlueprintInstallationJobOptions] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
