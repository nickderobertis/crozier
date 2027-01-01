

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .base_collection_pagination_count_response import BaseCollectionPaginationCountResponse
from .conversation_member import ConversationMember


class ConversationMemberCollectionResponse(BaseCollectionPaginationCountResponse):
    value: typing.Optional[typing.List[ConversationMember]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
