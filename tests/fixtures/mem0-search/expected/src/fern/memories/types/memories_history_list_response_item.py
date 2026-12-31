

import datetime as dt
import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .memories_history_list_response_item_event import MemoriesHistoryListResponseItemEvent
from .memories_history_list_response_item_input_item import MemoriesHistoryListResponseItemInputItem


class MemoriesHistoryListResponseItem(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Unique identifier for the history entry
    """

    memory_id: str = pydantic.Field()
    """
    Unique identifier of the associated memory
    """

    input: typing.List[MemoriesHistoryListResponseItemInputItem] = pydantic.Field()
    """
    The conversation input that led to this memory change
    """

    old_memory: typing.Optional[str] = pydantic.Field(default=None)
    """
    The previous state of the memory, if applicable
    """

    new_memory: str = pydantic.Field()
    """
    The new or updated state of the memory
    """

    user_id: str = pydantic.Field()
    """
    The identifier of the user associated with this memory
    """

    event: MemoriesHistoryListResponseItemEvent = pydantic.Field()
    """
    The type of event that occurred
    """

    metadata: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Additional metadata associated with the memory change
    """

    created_at: dt.datetime = pydantic.Field()
    """
    The timestamp when this history entry was created
    """

    updated_at: dt.datetime = pydantic.Field()
    """
    The timestamp when this history entry was last updated
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
