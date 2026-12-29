

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .stream_detail_response_status import StreamDetailResponseStatus
from .stream_detail_response_window import StreamDetailResponseWindow


class StreamDetailResponse(UniversalBaseModel):
    id: str
    name: str
    window: StreamDetailResponseWindow
    status: StreamDetailResponseStatus
    created_at: str
    updated_at: str
    cancelled_at: typing.Optional[str] = None
    archived_at: typing.Optional[str] = None
    total_items: typing.Optional[int] = None
    pending_items: typing.Optional[int] = None
    running_items: typing.Optional[int] = None
    completed_items: typing.Optional[int] = None
    failed_items: typing.Optional[int] = None
    cancelled_items: typing.Optional[int] = None
    completion_ratio: typing.Optional[float] = None
    total_prompt_tokens: typing.Optional[int] = None
    total_completion_tokens: typing.Optional[int] = None
    total_tokens: typing.Optional[int] = None
    total_cost_micros: typing.Optional[int] = None
    last_completion_at: typing.Optional[str] = None
    latest_completion_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
