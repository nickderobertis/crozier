

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MiraAchievement(UniversalBaseModel):
    id: typing.Optional[str] = None
    category: typing.Optional[str] = None
    sort_order: typing.Optional[int] = None
    xp_reward: typing.Optional[int] = None
    is_unlocked: bool
    unlocked_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
