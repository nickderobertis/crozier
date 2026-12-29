

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ForecastDay(UniversalBaseModel):
    date: dt.date = pydantic.Field()
    """
    The day, in the zone.
    """

    expected_person_led_micro: int = pydantic.Field()
    """
    What the rest of the day is expected to cost the person's own conversations, in micro-USD; zero on a day that is over.
    """

    expected_proactive_micro: int = pydantic.Field()
    """
    What the rest of the day's runs are expected to cost, in micro-USD: the runs of the items whose `half` is `proactive` and that name no `counted_in`.
    """

    person_led_micro: int = pydantic.Field()
    """
    What the person's own conversations spent that day so far, in micro-USD.
    """

    proactive_micro: int = pydantic.Field()
    """
    What proactive work spent that day so far, in micro-USD: the usage counted, or what the listed items' runs cost that day when that is more.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
