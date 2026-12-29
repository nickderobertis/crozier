

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .response_function_tool_call_status import ResponseFunctionToolCallStatus


class ResponseFunctionToolCall(UniversalBaseModel):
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
