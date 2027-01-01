

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .blueprint_export_job_status import BlueprintExportJobStatus
from .blueprint_id import BlueprintId
from .common_blueprint_job_fields import CommonBlueprintJobFields
from .s3reference import S3Reference


class BlueprintExportJob(CommonBlueprintJobFields):
    blueprint_id: typing.Optional[BlueprintId] = None
    status: typing.Optional[BlueprintExportJobStatus] = None
    download_file: typing.Optional[S3Reference] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
