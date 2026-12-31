

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .base_collection_pagination_count_response import BaseCollectionPaginationCountResponse
from .chat_message_hosted_content import ChatMessageHostedContent


class ChatMessageHostedContentCollectionResponse(BaseCollectionPaginationCountResponse):
    value: typing.Optional[typing.List[ChatMessageHostedContent]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
