

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .chat_completion_tool import ChatCompletionTool
from .fine_tune_chat_request_input_messages_item import FineTuneChatRequestInputMessagesItem
from .parallel_tool_calls import ParallelToolCalls


class FineTuneChatRequestInput(UniversalBaseModel):
    """
    The per-line training example of a fine-tuning input file for chat models using the supervised method.
    """

    messages: typing.Optional[typing.List[FineTuneChatRequestInputMessagesItem]] = None
    tools: typing.Optional[typing.List[ChatCompletionTool]] = pydantic.Field(default=None)
    """
    A list of tools the model may generate JSON inputs for.
    """

    parallel_tool_calls: typing.Optional[ParallelToolCalls] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
