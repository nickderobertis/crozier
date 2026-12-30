

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .integration_event_status import IntegrationEventStatus


class IntegrationEvent(UniversalBaseModel):
    id: typing.Optional[float] = pydantic.Field(default=None)
    """
    Unique identifier for the event record.
    """

    integration_id: typing.Optional[float] = pydantic.Field(default=None)
    """
    The ID of the webhook integration that generated this event.
    """

    event: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type of event.
    """

    status: typing.Optional[IntegrationEventStatus] = pydantic.Field(default=None)
    """
    Result of the webhook dispatch.
    """

    response_code: typing.Optional[float] = pydantic.Field(default=None)
    """
    HTTP status code returned by the webhook endpoint.
    """

    error_message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Error details if the webhook dispatch failed.
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    ISO 8601 timestamp of when the webhook was dispatched.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
