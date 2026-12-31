

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UpdateMemoryInput(UniversalBaseModel):
    """
    Input for updating an existing memory.
    """

    memory_id: str = pydantic.Field()
    """
    The unique identifier of the memory to update
    """

    text: str = pydantic.Field()
    """
    The new text content to update the memory with
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
