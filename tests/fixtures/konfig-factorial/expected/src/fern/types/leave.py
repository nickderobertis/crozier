

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .leave_half_day import LeaveHalfDay


class Leave(UniversalBaseModel):
    id: typing.Optional[int] = None
    approved: typing.Optional[bool] = None
    description: typing.Optional[str] = None
    employee_id: typing.Optional[int] = None
    finish_on: typing.Optional[str] = None
    half_day: typing.Optional[LeaveHalfDay] = None
    leave_type_id: typing.Optional[int] = None
    start_on: typing.Optional[str] = None
    employee_full_name: typing.Optional[str] = None
    leave_type_name: typing.Optional[str] = None
    hours_amount_in_cents: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
