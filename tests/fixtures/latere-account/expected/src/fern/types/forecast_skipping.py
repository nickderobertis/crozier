

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .forecast_skipping_why import ForecastSkippingWhy


class ForecastSkipping(UniversalBaseModel):
    """
    Where its next run is skipped, or, for a follow-up or a time of a list, waits; absent otherwise. A follow-up a limit stops is kept and runs once the limit lifts, within a day; a time of a list waits the same way within its trigger's lateness bound, and never past the next time of its list.
    """

    until: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Its next run that is not skipped, or when a follow-up or a time of a list that waits runs; absent when none is expected.
    """

    why: ForecastSkippingWhy = pydantic.Field()
    """
    Its weekly allowance is reached, or the proactive pool is spent.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
