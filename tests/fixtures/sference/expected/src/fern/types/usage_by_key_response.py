

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .usage_by_key_item import UsageByKeyItem
from .usage_by_tag_item import UsageByTagItem


class UsageByKeyResponse(UniversalBaseModel):
    period_start: dt.datetime
    period_end: dt.datetime
    items: typing.List[UsageByKeyItem]
    by_tag: typing.Optional[typing.List[UsageByTagItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
