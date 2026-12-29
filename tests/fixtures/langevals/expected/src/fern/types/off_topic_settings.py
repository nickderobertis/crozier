

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .allowed_topic import AllowedTopic
from .off_topic_settings_model import OffTopicSettingsModel


class OffTopicSettings(UniversalBaseModel):
    allowed_topics: typing.Optional[typing.List[AllowedTopic]] = pydantic.Field(default=None)
    """
    The list of topics and their short descriptions that the chatbot is allowed to talk about
    """

    model: typing.Optional[OffTopicSettingsModel] = pydantic.Field(default=None)
    """
    The model to use for evaluation
    """

    max_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    Max tokens allowed for evaluation
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
