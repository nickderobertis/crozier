

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .forecast_day import ForecastDay
from .forecast_item import ForecastItem


class Forecast(UniversalBaseModel):
    days: typing.List[ForecastDay] = pydantic.Field()
    """
    Every day of the month in the zone, the 1st first.
    """

    items: typing.List[ForecastItem] = pydantic.Field()
    """
    One entry for each of the person's triggers.
    """

    last_month_micro: int = pydantic.Field()
    """
    What last month spent in all, in the zone, in micro-USD.
    """

    person_led_per_day_micro: int = pydantic.Field()
    """
    What the person's own conversations spent a day on average over the last 28 days, in micro-USD: what each day ahead is expected to cost them.
    """

    pool_micro: int = pydantic.Field()
    """
    What proactive work may spend in a rolling 7 days now, in micro-USD, as the spending read's.
    """

    proactive_again_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the pool is spent now: when it frees up, as the oldest proactive spending leaves the 7 days. Adding credit frees it sooner.
    """

    proactive_skips_from: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    The first day a run is expected to be skipped because the proactive pool is spent, when that day is in the month; after `proactive_again_at` when the pool is spent now.
    """

    proactive_week_micro: int = pydantic.Field()
    """
    What proactive work spent in the last 7 days, in micro-USD, as the spending read's.
    """

    runs_out_on: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    The day by whose end what is expected from now would pass the credit, when that day is in the month. The person's own spending is still counted after it, at the same rate.
    """

    share_bps: int = pydantic.Field()
    """
    The share of the credit proactive work may use, in basis points, as the spending read's; assumed for the rest of the month.
    """

    spendable_micro: int = pydantic.Field()
    """
    The credit the wallet can spend now, in micro-USD, as the spending read's.
    """

    today: dt.date = pydantic.Field()
    """
    Today's date in the zone.
    """

    unlisted_proactive_micro: int = pydantic.Field()
    """
    What proactive work spent this month that no listed item's runs hold, in micro-USD: the person's own replies in a conversation a trigger started, a trigger since deleted, a turn not yet counted. Never below zero.
    """

    zone: str = pydantic.Field()
    """
    The time zone the month is read in.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
