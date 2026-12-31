

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .leave_webhook_half_day import LeaveWebhookHalfDay


class LeaveWebhook(UniversalBaseModel):
    id: typing.Optional[int] = None
    approved: typing.Optional[bool] = None
    employee_id: typing.Optional[int] = None
    start_on: typing.Optional[str] = None
    finish_on: typing.Optional[str] = None
    half_day: typing.Optional[LeaveWebhookHalfDay] = None
    leave_type_id: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
