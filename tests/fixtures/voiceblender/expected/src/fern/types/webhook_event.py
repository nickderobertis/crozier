

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .webhook_event_type import WebhookEventType


class WebhookEvent(UniversalBaseModel):
    """
    Event envelope delivered via HTTP POST to registered webhook URLs. Event-specific fields are flattened into the top-level object (no "data" wrapper). Includes X-Signature-256 header when a secret is configured, and an X-Event-Id header equal to the event_id field.
    """

    type: WebhookEventType
    timestamp: dt.datetime
    event_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Stable per-event idempotency key; identical across delivery retries and across all subscribers of the event.
    """

    instance_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Instance identifier
    """

    custom_data: typing.Optional[typing.Any] = pydantic.Field(default=None)
    """
    Opaque application JSON attached to the event's leg via custom_data at leg creation, answer, ring or early-media. Any JSON value. Absent when the leg has none.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
