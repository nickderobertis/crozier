

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .response_function_tool_call_status import ResponseFunctionToolCallStatus
from .response_output_message_role import ResponseOutputMessageRole
from .response_output_message_status import ResponseOutputMessageStatus
from .response_output_text import ResponseOutputText
from .response_reasoning_summary_part import ResponseReasoningSummaryPart


class ResponseItemOutputItem_Message(UniversalBaseModel):
    type: typing.Literal["message"] = "message"
    id: str
    role: typing.Optional[ResponseOutputMessageRole] = None
    status: typing.Optional[ResponseOutputMessageStatus] = None
    content: typing.List[ResponseOutputText]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ResponseItemOutputItem_Reasoning(UniversalBaseModel):
    type: typing.Literal["reasoning"] = "reasoning"
    id: str
    summary: typing.Optional[typing.List[ResponseReasoningSummaryPart]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ResponseItemOutputItem_FunctionCall(UniversalBaseModel):
    type: typing.Literal["function_call"] = "function_call"
    id: str
    call_id: str
    name: str
    arguments: typing.Optional[str] = None
    status: typing.Optional[ResponseFunctionToolCallStatus] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


ResponseItemOutputItem = typing_extensions.Annotated[
    typing.Union[ResponseItemOutputItem_Message, ResponseItemOutputItem_Reasoning, ResponseItemOutputItem_FunctionCall],
    pydantic.Field(discriminator="type"),
]
