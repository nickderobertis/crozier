

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EventFull(UniversalBaseModel):
    """
    Full event object with data (returned when include=event.data).
    """

    id: typing.Optional[str] = None
    tenant_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The tenant this event belongs to.
    """

    destination_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The destination this event was delivered to.
    """

    topic: typing.Optional[str] = None
    time: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Time the event was received.
    """

    eligible_for_retry: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether this event can be retried.
    """

    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    data: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    The event payload data.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
