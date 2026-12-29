

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ApiKeyRead(UniversalBaseModel):
    name: typing.Optional[str] = None
    last_used_at: typing.Optional[dt.datetime] = None
    total_uses: typing.Optional[int] = None
    is_active: typing.Optional[bool] = None
    id: str
    api_key: str
    user_id: str
    created_at: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
