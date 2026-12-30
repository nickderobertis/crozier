

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DepartmentItem(UniversalBaseModel):
    id: str
    name: str
    created_at: dt.datetime
    deleted_at: typing.Optional[dt.datetime] = None
    member_count: typing.Optional[int] = None
    head_user_ids: typing.Optional[typing.List[str]] = None
    monthly_limit_micros: typing.Optional[int] = None
    daily_limit_micros: typing.Optional[int] = None
    member_default_monthly_limit_micros: typing.Optional[int] = None
    member_default_daily_limit_micros: typing.Optional[int] = None
    model_allowlist: typing.Optional[typing.List[str]] = None
    month_spend_micros: typing.Optional[int] = None
    day_spend_micros: typing.Optional[int] = None
    blocked: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
