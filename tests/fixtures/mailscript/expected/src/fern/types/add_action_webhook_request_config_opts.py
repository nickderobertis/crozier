

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .add_action_webhook_request_config_opts_method import AddActionWebhookRequestConfigOptsMethod


class AddActionWebhookRequestConfigOpts(UniversalBaseModel):
    headers: typing.Dict[str, typing.Any]
    method: AddActionWebhookRequestConfigOptsMethod

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
