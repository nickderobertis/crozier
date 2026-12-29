

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_notification_webhook import EventNotificationWebhook


class EventNotification(UniversalBaseModel):
    """
    A Webhook Subscription Schema
    """

    webhook: typing_extensions.Annotated[
        EventNotificationWebhook,
        FieldMetadata(alias="Webhook"),
        pydantic.Field(alias="Webhook", description="A Webhook Schema"),
    ]
    """
    A Webhook Schema
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
