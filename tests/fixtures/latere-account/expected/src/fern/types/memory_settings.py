

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .memory_settings_review import MemorySettingsReview


class MemorySettings(UniversalBaseModel):
    chats: bool = pydantic.Field()
    """
    Search past chats: whether a conversation can search and read the person's other conversations, in a project only that project's. On by default.
    """

    remember: bool = pydantic.Field()
    """
    Remember new things: whether conversations save memories. On by default.
    """

    review: MemorySettingsReview = pydantic.Field()
    """
    What happens to what tidying memory changed at night: `apply` applies it and shows the person what changed, `ask` holds it for their OK. `apply` by default.
    """

    sensitive: bool = pydantic.Field()
    """
    Include sensitive topics: whether memories about health, beliefs and the like are kept. Off by default.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
