

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .anthropic_message_content_item import AnthropicMessageContentItem
from .anthropic_message_role import AnthropicMessageRole


class AnthropicMessage(UniversalBaseModel):
    """
    One Anthropic message turn with role-tagged content blocks.
    """

    role: AnthropicMessageRole
    content: typing.List[AnthropicMessageContentItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
