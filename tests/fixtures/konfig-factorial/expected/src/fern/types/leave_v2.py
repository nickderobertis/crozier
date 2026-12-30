

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .leave_v2half_day import LeaveV2HalfDay


class LeaveV2(UniversalBaseModel):
    id: typing.Optional[int] = None
    approved: typing.Optional[bool] = None
    description: typing.Optional[str] = None
    employee_id: typing.Optional[int] = None
    start_on: typing.Optional[str] = None
    finish_on: typing.Optional[str] = None
    half_day: typing.Optional[LeaveV2HalfDay] = None
    leave_type_id: typing.Optional[int] = None
    leave_type_name: typing.Optional[str] = None
    employee_full_name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
