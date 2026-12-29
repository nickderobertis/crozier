

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LlamaParseWebhookConfiguration(UniversalBaseModel):
    webhook_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Webhook URL for receiving parsing notifications
    """

    webhook_headers: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Custom headers to include in webhook requests
    """

    webhook_events: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of events that trigger webhook notifications
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
