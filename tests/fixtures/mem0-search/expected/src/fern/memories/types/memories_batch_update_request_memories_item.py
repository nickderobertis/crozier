

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MemoriesBatchUpdateRequestMemoriesItem(UniversalBaseModel):
    memory_id: str = pydantic.Field()
    """
    The unique identifier of the memory to update
    """

    text: str = pydantic.Field()
    """
    The new text content for the memory
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
