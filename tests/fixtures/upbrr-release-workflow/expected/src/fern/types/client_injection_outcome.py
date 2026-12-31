

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .stage_status import StageStatus
from .workflow_failure import WorkflowFailure


class ClientInjectionOutcome(UniversalBaseModel):
    failures: typing.Optional[typing.List[WorkflowFailure]] = None
    message: typing.Optional[str] = None
    status: StageStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
