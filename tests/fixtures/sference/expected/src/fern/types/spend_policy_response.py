

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SpendPolicyResponse(UniversalBaseModel):
    monthly_limit_micros: typing.Optional[int] = None
    daily_limit_micros: typing.Optional[int] = None
    effective_monthly_limit_micros: typing.Optional[int] = None
    effective_daily_limit_micros: typing.Optional[int] = None
    month_spend_micros: typing.Optional[int] = None
    day_spend_micros: typing.Optional[int] = None
    blocked: typing.Optional[bool] = None
    member_default_monthly_limit_micros: typing.Optional[int] = None
    member_default_daily_limit_micros: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
