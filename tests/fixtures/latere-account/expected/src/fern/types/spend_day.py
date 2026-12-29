

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SpendDay(UniversalBaseModel):
    date: dt.date = pydantic.Field()
    """
    The UTC day.
    """

    person_led_micro: int = pydantic.Field()
    """
    What the person's own sessions spent that day, in micro-USD, the turns wakes began in them included.
    """

    proactive_micro: int = pydantic.Field()
    """
    What the sessions a trigger's firing started spent that day, in micro-USD.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
