

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .frozen_team_assignment_summary import FrozenTeamAssignmentSummary
from .run_start_response_api_version import RunStartResponseApiVersion
from .semantic_phase import SemanticPhase


class RunStartResponse(UniversalBaseModel):
    """
    Acknowledge a started run, with its initial semantic status.
    """

    api_version: typing.Optional[RunStartResponseApiVersion] = None
    run_id: str
    status: str
    nickname: typing.Optional[str] = None
    semantic_status: typing.Optional[SemanticPhase] = None
    eligible: typing.Optional[bool] = None
    frozen_assignment: typing.Optional[FrozenTeamAssignmentSummary] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
