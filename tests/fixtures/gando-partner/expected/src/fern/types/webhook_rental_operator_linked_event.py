

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .webhook_rental_operator_linked_event_data import WebhookRentalOperatorLinkedEventData
from .webhook_rental_operator_linked_event_event import WebhookRentalOperatorLinkedEventEvent


class WebhookRentalOperatorLinkedEvent(UniversalBaseModel):
    event: WebhookRentalOperatorLinkedEventEvent = pydantic.Field()
    """
    Webhook event name
    """

    created_at: dt.datetime = pydantic.Field()
    """
    Event creation timestamp (ISO 8601)
    """

    data: WebhookRentalOperatorLinkedEventData = pydantic.Field()
    """
    Rental operator link event payload
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
