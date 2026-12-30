

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_cancel_response_api_version import RunCancelResponseApiVersion


class RunCancelResponse(UniversalBaseModel):
    """
    Acknowledge an (idempotent) run-cancel request.
    """

    api_version: typing.Optional[RunCancelResponseApiVersion] = None
    run_id: str
    status: str
    cancelled: bool
    accepted: typing.Optional[bool] = None
    applied: typing.Optional[bool] = None
    action_status: typing.Optional[str] = None
    idempotency_key: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
