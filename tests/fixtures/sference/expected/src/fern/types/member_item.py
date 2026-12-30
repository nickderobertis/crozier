

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .member_item_daily_limit_source import MemberItemDailyLimitSource
from .member_item_monthly_limit_source import MemberItemMonthlyLimitSource
from .member_item_role import MemberItemRole
from .member_model_cap import MemberModelCap


class MemberItem(UniversalBaseModel):
    user_id: str
    email: str
    role: MemberItemRole
    is_active: bool
    created_at: dt.datetime
    department_id: typing.Optional[str] = None
    is_department_head: typing.Optional[bool] = None
    monthly_limit_micros: typing.Optional[int] = None
    daily_limit_micros: typing.Optional[int] = None
    effective_monthly_limit_micros: typing.Optional[int] = None
    effective_daily_limit_micros: typing.Optional[int] = None
    monthly_limit_source: typing.Optional[MemberItemMonthlyLimitSource] = None
    daily_limit_source: typing.Optional[MemberItemDailyLimitSource] = None
    month_spend_micros: typing.Optional[int] = None
    day_spend_micros: typing.Optional[int] = None
    blocked: typing.Optional[bool] = None
    model_caps: typing.Optional[typing.List[MemberModelCap]] = None
    model_allowlist: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
