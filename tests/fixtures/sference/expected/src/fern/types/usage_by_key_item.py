

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UsageByKeyItem(UniversalBaseModel):
    api_key_id: str
    name: str
    prefix: str
    tag: typing.Optional[str] = None
    owner_email: str
    department_id: typing.Optional[str] = None
    revoked: typing.Optional[bool] = None
    last_used_at: typing.Optional[dt.datetime] = None
    requests: typing.Optional[int] = None
    total_tokens: typing.Optional[int] = None
    cost_micros: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
