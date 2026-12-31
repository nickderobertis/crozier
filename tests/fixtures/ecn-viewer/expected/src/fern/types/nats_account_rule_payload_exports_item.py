

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nats_account_rule_payload_exports_item_response_type import NatsAccountRulePayloadExportsItemResponseType
from .nats_account_rule_payload_exports_item_type import NatsAccountRulePayloadExportsItemType


class NatsAccountRulePayloadExportsItem(UniversalBaseModel):
    name: typing.Optional[str] = None
    subject: typing.Optional[str] = None
    type: typing.Optional[NatsAccountRulePayloadExportsItemType] = None
    description: typing.Optional[str] = None
    info_url: typing.Optional[str] = None
    token_req: typing.Optional[bool] = None
    response_type: typing.Optional[NatsAccountRulePayloadExportsItemResponseType] = None
    account_token_position: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
