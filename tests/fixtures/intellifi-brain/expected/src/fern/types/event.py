

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_topic import EventTopic
from .id_read_only import IdReadOnly
from .time_created import TimeCreated
from .time_event import TimeEvent
from .time_expire import TimeExpire
from .url import Url


class Event(UniversalBaseModel):
    id: typing.Optional[IdReadOnly] = None
    payload: typing.Optional[typing.Any] = pydantic.Field(default=None)
    """
    An object containing the payload, if any, of the event.
    """

    time_created: typing.Optional[TimeCreated] = None
    time_event: typing.Optional[TimeEvent] = None
    time_expire: typing.Optional[TimeExpire] = None
    topic: typing.Optional[EventTopic] = None
    url: typing.Optional[Url] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
