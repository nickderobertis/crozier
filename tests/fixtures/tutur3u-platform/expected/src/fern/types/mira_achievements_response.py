

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .mira_achievement import MiraAchievement
from .mira_achievement_stats import MiraAchievementStats


class MiraAchievementsResponse(UniversalBaseModel):
    achievements: typing.List[MiraAchievement]
    grouped: typing.Dict[str, typing.List[MiraAchievement]]
    stats: MiraAchievementStats

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
