

import datetime as dt
import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_leave_details_id_response_days_item_leave_type import GetLeaveDetailsIdResponseDaysItemLeaveType


class GetLeaveDetailsIdResponseDaysItem(UniversalBaseModel):
    id: typing.Optional[int] = None
    leave_date: typing.Optional[dt.date] = None
    leave_type: typing.Optional[GetLeaveDetailsIdResponseDaysItemLeaveType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
