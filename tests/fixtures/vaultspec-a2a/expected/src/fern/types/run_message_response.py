

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_message_response_api_version import RunMessageResponseApiVersion


class RunMessageResponse(UniversalBaseModel):
    """
    Acknowledge a follow-up turn as accepted for dispatch.

    Acceptance is not completion: the turn is handed to the worker and the run
    continues asynchronously, so a caller reconciles progress from the stream or
    run-status rather than from this body.
    """

    api_version: typing.Optional[RunMessageResponseApiVersion] = None
    run_id: str
    accepted: typing.Optional[bool] = None
    applied: typing.Optional[bool] = None
    action_status: str
    action_id: typing.Optional[str] = None
    idempotency_key: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
