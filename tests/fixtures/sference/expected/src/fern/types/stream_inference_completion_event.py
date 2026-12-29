

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class StreamInferenceCompletionEvent(UniversalBaseModel):
    completion_id: str
    response_id: typing.Optional[str] = None
    custom_id: typing.Optional[str] = None
    status: str
    result: typing.Optional[typing.Dict[str, typing.Any]] = None
    error: typing.Optional[typing.Dict[str, typing.Any]] = None
    prompt_tokens: typing.Optional[int] = None
    completion_tokens: typing.Optional[int] = None
    total_tokens: typing.Optional[int] = None
    cost_micros: typing.Optional[int] = None
    completed_at: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
