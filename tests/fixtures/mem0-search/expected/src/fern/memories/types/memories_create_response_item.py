

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .memories_create_response_item_data import MemoriesCreateResponseItemData
from .memories_create_response_item_event import MemoriesCreateResponseItemEvent


class MemoriesCreateResponseItem(UniversalBaseModel):
    id: str
    data: MemoriesCreateResponseItemData
    event: MemoriesCreateResponseItemEvent

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
