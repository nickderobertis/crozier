

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_permission_respond_response_api_version import RunPermissionRespondResponseApiVersion


class RunPermissionRespondResponse(UniversalBaseModel):
    """
    Report what an answer did, including when it did nothing.

    ``accepted`` says the answer was taken; ``applied`` reports whether the
    worker had durably confirmed applying this request's resolution when this
    response was assembled - never whether THIS call resumed the run. A first
    accepted answer therefore returns ``applied`` false with ``action_status``
    ``accepted_not_applied``: the resume is dispatched and application is
    confirmed asynchronously. A duplicate replays the stored outcome rather
    than acting twice - byte-identical to the first response until that
    confirmation lands, ``applied`` true after it - so a caller retrying after
    a lost response learns the current outcome instead of re-answering. An
    answer arriving after the request was already applied reports ``accepted``
    with ``applied`` true and ``action_status`` ``duplicate``.
    """

    api_version: typing.Optional[RunPermissionRespondResponseApiVersion] = None
    run_id: str
    request_id: str
    accepted: bool
    applied: bool
    action_status: str
    approval_status: typing.Optional[str] = None
    idempotency_key: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
