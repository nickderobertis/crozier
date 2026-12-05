

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .chat_completion_named_tool_choice_type import ChatCompletionNamedToolChoiceType
from .function3 import Function3


class ChatCompletionNamedToolChoice(UniversalBaseModel):
    type: ChatCompletionNamedToolChoiceType = pydantic.Field()
    """
    The type of the tool. Currently, only `function` is supported.
    """

    function: Function3

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
