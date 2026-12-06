

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .completion_stream_output import CompletionStreamOutput
from .stream_error import StreamError


class CompletionStreamV1Response(UniversalBaseModel):
    """
    Error of the response (if any).
    """

    request_id: typing.Optional[str] = None
    output: typing.Optional[CompletionStreamOutput] = None
    error: typing.Optional[StreamError] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
