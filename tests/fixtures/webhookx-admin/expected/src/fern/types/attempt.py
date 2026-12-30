

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .attempt_error_code import AttemptErrorCode
from .attempt_request import AttemptRequest
from .attempt_response import AttemptResponse
from .attempt_status import AttemptStatus
from .attempt_trigger_mode import AttemptTriggerMode


class Attempt(UniversalBaseModel):
    id: typing.Optional[str] = None
    event_id: typing.Optional[str] = None
    endpoint_id: typing.Optional[str] = None
    status: typing.Optional[AttemptStatus] = None
    attempt_number: typing.Optional[int] = None
    scheduled_at: typing.Optional[int] = None
    attempted_at: typing.Optional[int] = None
    trigger_mode: typing.Optional[AttemptTriggerMode] = None
    exhausted: typing.Optional[bool] = None
    error_code: typing.Optional[AttemptErrorCode] = None
    request: typing.Optional[AttemptRequest] = None
    response: typing.Optional[AttemptResponse] = None
    created_at: typing.Optional[int] = None
    updated_at: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
