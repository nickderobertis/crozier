

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .tool_call_id import ToolCallId
from .tool_call_status_error_class import ToolCallStatusErrorClass
from .tool_call_status_status import ToolCallStatusStatus


class ToolCallStatus(UniversalBaseModel):
    tool_call_id: ToolCallId
    tool_type: str
    status: ToolCallStatusStatus
    created_at: typing.Optional[float] = None
    started_at: typing.Optional[float] = None
    finished_at: typing.Optional[float] = None
    expires_at: typing.Optional[float] = None
    error_class: typing.Optional[ToolCallStatusErrorClass] = None
    error: typing.Optional[str] = None
    status_url: str
    results_url: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
