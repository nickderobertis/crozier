

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SiteRoundStats(UniversalBaseModel):
    """
    Statistics for a round
    """

    today_goal: typing.Optional[int] = None
    today_actual: typing.Optional[int] = None
    yesterday_goal: typing.Optional[int] = None
    yesterday_actual: typing.Optional[int] = None
    month_goal: typing.Optional[int] = None
    month_actual: typing.Optional[int] = None
    positive_users: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
