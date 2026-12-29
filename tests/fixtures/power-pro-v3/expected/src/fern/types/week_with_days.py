

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .week import Week
from .week_with_days_days_item import WeekWithDaysDaysItem


class WeekWithDays(Week):
    days: typing.Optional[typing.List[WeekWithDaysDaysItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
