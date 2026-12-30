

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .hris_event_type import HrisEventType
from .webhook_event import WebhookEvent


class HrisWebhookEvent(WebhookEvent):
    event_type: typing.Optional[HrisEventType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
