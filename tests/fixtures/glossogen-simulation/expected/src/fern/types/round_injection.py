

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RoundInjection(UniversalBaseModel):
    """
    A scenario injection delivered to an agent at a round boundary.

    Mirrors the ``InjectionDelivered`` event. One entry per delivery; the
    same injection text is typically delivered to every agent on a channel.
    """

    round_number: int
    agent_id: str
    text: str
    timestamp: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
