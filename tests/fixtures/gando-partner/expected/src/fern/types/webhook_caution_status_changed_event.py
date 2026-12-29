

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .webhook_caution_status_changed_event_data import WebhookCautionStatusChangedEventData
from .webhook_caution_status_changed_event_event import WebhookCautionStatusChangedEventEvent


class WebhookCautionStatusChangedEvent(UniversalBaseModel):
    event: WebhookCautionStatusChangedEventEvent = pydantic.Field()
    """
    Webhook event name. Reflects the most specific subscribed event matched by this transition.
    """

    created_at: dt.datetime = pydantic.Field()
    """
    Event creation timestamp (ISO 8601)
    """

    data: WebhookCautionStatusChangedEventData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
