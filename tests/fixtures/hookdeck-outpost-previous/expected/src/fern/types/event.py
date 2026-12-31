

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Event(UniversalBaseModel):
    id: typing.Optional[str] = None
    tenant_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The tenant this event belongs to.
    """

    matched_destination_ids: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The destination IDs that this event was routed to based on topic and filter matching.
    """

    topic: typing.Optional[str] = None
    time: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Time the event was received/processed.
    """

    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = pydantic.Field(default=None)
    """
    Key-value string pairs of metadata associated with the event.
    """

    data: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Freeform JSON data of the event.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
