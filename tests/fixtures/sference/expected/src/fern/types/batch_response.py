

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .batch_response_status import BatchResponseStatus
from .batch_response_window import BatchResponseWindow


class BatchResponse(UniversalBaseModel):
    id: str
    status: BatchResponseStatus
    window: BatchResponseWindow
    request_count: int
    created_at: str
    updated_at: str
    completed_at: typing.Optional[str] = None
    total_prompt_tokens: typing.Optional[int] = None
    total_completion_tokens: typing.Optional[int] = None
    total_tokens: typing.Optional[int] = None
    total_cost_micros: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
