

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .memories_history_list_response_item_input_item_role import MemoriesHistoryListResponseItemInputItemRole


class MemoriesHistoryListResponseItemInputItem(UniversalBaseModel):
    role: MemoriesHistoryListResponseItemInputItemRole = pydantic.Field()
    """
    The role of the speaker in the conversation
    """

    content: str = pydantic.Field()
    """
    The content of the message
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
