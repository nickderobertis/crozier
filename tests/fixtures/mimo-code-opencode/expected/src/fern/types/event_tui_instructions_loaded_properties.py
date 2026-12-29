

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EventTuiInstructionsLoadedProperties(UniversalBaseModel):
    files: typing.List[str] = pydantic.Field()
    """
    Display labels of loaded instruction files: worktree-relative path, ~-path, or absolute
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
