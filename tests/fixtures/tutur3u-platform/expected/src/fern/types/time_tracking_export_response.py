

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .time_tracking_export_pagination import TimeTrackingExportPagination


class TimeTrackingExportResponse(UniversalBaseModel):
    data: typing.List[typing.Dict[str, typing.Any]]
    pagination: TimeTrackingExportPagination

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
