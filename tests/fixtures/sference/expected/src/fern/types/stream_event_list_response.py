

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .stream_event_list_response_object import StreamEventListResponseObject
from .stream_inference_completion_event import StreamInferenceCompletionEvent


class StreamEventListResponse(UniversalBaseModel):
    object: typing.Optional[StreamEventListResponseObject] = None
    data: typing.List[StreamInferenceCompletionEvent]
    has_more: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
