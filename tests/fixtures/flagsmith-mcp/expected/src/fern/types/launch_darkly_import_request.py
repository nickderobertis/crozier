

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .launch_darkly_import_request_status import LaunchDarklyImportRequestStatus


class LaunchDarklyImportRequest(UniversalBaseModel):
    id: typing.Optional[int] = None
    created_by: typing.Optional[str] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    completed_at: typing.Optional[dt.datetime] = None
    status: LaunchDarklyImportRequestStatus
    project: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
