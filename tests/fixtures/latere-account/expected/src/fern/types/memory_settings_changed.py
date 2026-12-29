

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .memory_settings_changed_review import MemorySettingsChangedReview


class MemorySettingsChanged(UniversalBaseModel):
    chats: bool
    deleted_sensitive: int = pydantic.Field()
    """
    How many memories marked sensitive this change deleted.
    """

    remember: bool
    review: MemorySettingsChangedReview
    sensitive: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
