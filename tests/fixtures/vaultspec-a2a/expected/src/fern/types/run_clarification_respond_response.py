

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_clarification_respond_response_api_version import RunClarificationRespondResponseApiVersion


class RunClarificationRespondResponse(UniversalBaseModel):
    """
    Report the durable outcome of a questionnaire resolution.

    Identical retries replay the journal outcome without dispatch while a lease
    is fresh. ``applied`` becomes true only after the request-scoped checkpoint
    receipt matches the accepted resolution fingerprint, including when a retry
    follows a lost response after the graph already advanced.
    """

    api_version: typing.Optional[RunClarificationRespondResponseApiVersion] = None
    run_id: str
    request_id: str
    accepted: bool
    applied: typing.Optional[bool] = None
    action_status: str
    idempotency_key: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
