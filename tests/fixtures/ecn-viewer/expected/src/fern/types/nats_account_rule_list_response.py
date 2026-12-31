

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nats_account_rule_payload import NatsAccountRulePayload


class NatsAccountRuleListResponse(UniversalBaseModel):
    rules: typing.Optional[typing.List[NatsAccountRulePayload]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
