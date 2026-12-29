

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .add_action_webhook_request_config import AddActionWebhookRequestConfig
from .add_action_webhook_request_type import AddActionWebhookRequestType


class AddActionWebhookRequest(UniversalBaseModel):
    name: str
    type: AddActionWebhookRequestType
    config: AddActionWebhookRequestConfig

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
