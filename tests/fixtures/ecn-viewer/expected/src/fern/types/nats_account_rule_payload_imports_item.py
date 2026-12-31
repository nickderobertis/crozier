

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nats_account_rule_payload_imports_item_type import NatsAccountRulePayloadImportsItemType


class NatsAccountRulePayloadImportsItem(UniversalBaseModel):
    name: typing.Optional[str] = None
    subject: typing.Optional[str] = None
    type: typing.Optional[NatsAccountRulePayloadImportsItemType] = None
    account: typing.Optional[str] = None
    token: typing.Optional[str] = None
    to: typing.Optional[str] = None
    local_subject: typing.Optional[str] = None
    share: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
