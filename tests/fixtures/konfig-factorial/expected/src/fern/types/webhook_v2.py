

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WebhookV2(UniversalBaseModel):
    id: typing.Optional[int] = None
    subscription_type: typing.Optional[str] = None
    name: typing.Optional[str] = None
    challenge: typing.Optional[str] = None
    target_url: typing.Optional[str] = None
    company_id: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
