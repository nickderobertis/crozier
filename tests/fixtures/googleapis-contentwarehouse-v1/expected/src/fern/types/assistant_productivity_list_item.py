

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AssistantProductivityListItem(UniversalBaseModel):
    """
    A message to represent an item in a list. Just a basic string for now, but extensible for the future.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    [REQUIRED] The name of the list item.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
