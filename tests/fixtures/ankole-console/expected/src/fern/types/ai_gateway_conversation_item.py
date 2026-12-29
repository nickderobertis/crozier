

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ai_gateway_conversation_item_channel_kind import AiGatewayConversationItemChannelKind
from .ai_gateway_conversation_item_kind import AiGatewayConversationItemKind


class AiGatewayConversationItem(UniversalBaseModel):
    channel_kind: typing.Optional[AiGatewayConversationItemChannelKind] = None
    conversation_key: str
    display_name: typing.Optional[str] = None
    ended_at: typing.Optional[str] = None
    id: str
    inserted_at: str
    kind: AiGatewayConversationItemKind
    message_count: int
    metadata: typing.Dict[str, typing.Any]
    signal_adapter: typing.Optional[str] = None
    subject_uid: str
    updated_at: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
