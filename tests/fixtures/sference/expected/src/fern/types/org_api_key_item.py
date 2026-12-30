

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class OrgApiKeyItem(UniversalBaseModel):
    id: str
    name: str
    prefix: str
    tag: typing.Optional[str] = None
    owner_user_id: str
    owner_email: str
    department_id: typing.Optional[str] = None
    created_at: dt.datetime
    last_used_at: typing.Optional[dt.datetime] = None
    revoked_at: typing.Optional[dt.datetime] = None
    monthly_limit_micros: typing.Optional[int] = None
    daily_limit_micros: typing.Optional[int] = None
    month_spend_micros: typing.Optional[int] = None
    day_spend_micros: typing.Optional[int] = None
    blocked: typing.Optional[bool] = None
    ceiling_monthly_micros: typing.Optional[int] = None
    ceiling_daily_micros: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
