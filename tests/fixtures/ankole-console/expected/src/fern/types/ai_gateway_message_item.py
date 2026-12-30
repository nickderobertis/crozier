

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ai_gateway_message_item_status import AiGatewayMessageItemStatus
from .ai_gateway_message_item_type import AiGatewayMessageItemType


class AiGatewayMessageItem(UniversalBaseModel):
    content: typing.List[typing.Dict[str, typing.Any]]
    conversation_id: str
    id: str
    inserted_at: str
    metadata: typing.Dict[str, typing.Any]
    previous_message_id: typing.Optional[str] = None
    status: AiGatewayMessageItemStatus
    subject_uid: str
    type: AiGatewayMessageItemType
    updated_at: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
