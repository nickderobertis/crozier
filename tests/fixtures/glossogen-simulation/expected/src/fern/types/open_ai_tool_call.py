

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .open_ai_function_call import OpenAiFunctionCall
from .open_ai_tool_call_type import OpenAiToolCallType


class OpenAiToolCall(UniversalBaseModel):
    """
    One OpenAI assistant tool call.
    """

    id: str
    type: typing.Optional[OpenAiToolCallType] = None
    function: OpenAiFunctionCall

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
