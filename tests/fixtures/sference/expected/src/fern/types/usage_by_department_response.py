

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .usage_by_department_item import UsageByDepartmentItem


class UsageByDepartmentResponse(UniversalBaseModel):
    period_start: dt.datetime
    period_end: dt.datetime
    items: typing.List[UsageByDepartmentItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
