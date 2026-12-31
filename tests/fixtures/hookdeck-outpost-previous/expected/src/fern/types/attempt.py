

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .attempt_event import AttemptEvent
from .attempt_status import AttemptStatus
from .destination import Destination


class Attempt(UniversalBaseModel):
    """
    An attempt represents a single delivery attempt of an event to a destination.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier for this attempt.
    """

    tenant_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The tenant this attempt belongs to.
    """

    status: typing.Optional[AttemptStatus] = pydantic.Field(default=None)
    """
    The attempt status.
    """

    time: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Time the attempt was made.
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    Response status code or error code.
    """

    response_data: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Response data from the attempt. Only included when include=response_data.
    """

    attempt_number: typing.Optional[int] = pydantic.Field(default=None)
    """
    The attempt number (1 for first attempt, 2+ for retries).
    """

    manual: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether this attempt was manually triggered (e.g., a retry initiated by a user).
    """

    event_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the associated event.
    """

    destination_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The destination ID this attempt was sent to.
    """

    event: typing.Optional[AttemptEvent] = pydantic.Field(default=None)
    """
    The associated event object. Only present when include=event or include=event.data.
    """

    destination: typing.Optional[Destination] = pydantic.Field(default=None)
    """
    The destination object. Only present when include=destination.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
