

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .forecast_item_day import ForecastItemDay
from .forecast_item_fires_on import ForecastItemFiresOn
from .forecast_item_half import ForecastItemHalf
from .forecast_skipping import ForecastSkipping


class ForecastItem(UniversalBaseModel):
    allowance_skips: int = pydantic.Field()
    """
    How many of the expected runs its own allowance would skip.
    """

    counted_in: typing.Optional[str] = pydantic.Field(default=None)
    """
    For a follow-up in a conversation another listed trigger started: that trigger. Its runs are inside that trigger's month and count toward its allowance.
    """

    days: typing.List[ForecastItemDay] = pydantic.Field()
    """
    Every day of the month in the zone.
    """

    expected_at: typing.Optional[typing.List[dt.datetime]] = pydantic.Field(default=None)
    """
    For a schedule, a list of times or a follow-up, the times of its runs expected this month, skipped ones included.
    """

    expected_runs: int = pydantic.Field()
    """
    How many runs are expected this month, skipped ones included.
    """

    fires_on: ForecastItemFiresOn = pydantic.Field()
    """
    How it runs: on a schedule, when an event arrives, once at a time, as a follow-up does, or once at each time of a list it was given.
    """

    forecast_micro: typing.Optional[int] = pydantic.Field(default=None)
    """
    What its month comes to: `spent_micro` and the runs expected that are not skipped, in micro-USD; absent with no `per_run_micro`.
    """

    half: ForecastItemHalf = pydantic.Field()
    """
    Where its runs are billed: `person_led` for a follow-up, or a trigger continuing one conversation, in a conversation the person started, whose runs their own average already holds.
    """

    most_micro: typing.Optional[int] = pydantic.Field(default=None)
    """
    With no `per_run_micro`, an allowance and not paused: the most it can spend by the month's end, its allowance over the time left, in micro-USD.
    """

    paused: bool = pydantic.Field()
    """
    It is paused, so nothing more is expected of it.
    """

    per_day: typing.Optional[float] = pydantic.Field(default=None)
    """
    For a trigger on events, its runs a day over the last 28 days, or since it was made.
    """

    per_run_micro: typing.Optional[int] = pydantic.Field(default=None)
    """
    The mean cost of its latest five runs that worked, in micro-USD; absent before its first.
    """

    per_week_micro: typing.Optional[int] = pydantic.Field(default=None)
    """
    Its weekly allowance, in micro-USD; absent without one.
    """

    runs: int = pydantic.Field()
    """
    How many of its runs worked this month so far.
    """

    share_skips: int = pydantic.Field()
    """
    How many of the expected runs the proactive pool would skip.
    """

    skipping: typing.Optional[ForecastSkipping] = None
    spent_micro: int = pydantic.Field()
    """
    What its runs cost this month so far, in micro-USD.
    """

    trigger_id: str = pydantic.Field()
    """
    The trigger, as the agents' API names it.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
