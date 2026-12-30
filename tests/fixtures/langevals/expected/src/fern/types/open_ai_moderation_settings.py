

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .open_ai_moderation_categories import OpenAiModerationCategories
from .open_ai_moderation_settings_model import OpenAiModerationSettingsModel


class OpenAiModerationSettings(UniversalBaseModel):
    model: typing.Optional[OpenAiModerationSettingsModel] = pydantic.Field(default=None)
    """
    The model version to use, `text-moderation-latest` will be automatically upgraded over time, while `text-moderation-stable` will only be updated with advanced notice by OpenAI.
    """

    categories: typing.Optional[OpenAiModerationCategories] = pydantic.Field(default=None)
    """
    The categories of content to check for moderation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
