

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LeaderboardV1LeaderboardEntry(UniversalBaseModel):
    name: typing.Optional[str] = None
    deaths: typing.Optional[int] = None
    kills: typing.Optional[int] = None
    hours_played: typing.Optional[float] = None
    user_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
