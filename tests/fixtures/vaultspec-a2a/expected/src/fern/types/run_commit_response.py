

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .frozen_team_assignment_summary import FrozenTeamAssignmentSummary
from .run_commit_response_api_version import RunCommitResponseApiVersion
from .run_commit_response_stage import RunCommitResponseStage
from .semantic_phase import SemanticPhase


class RunCommitResponse(UniversalBaseModel):
    """
    Acknowledge a run committed against a prepared reservation.

    Returned by the ``commit`` stage. The reservation is consumed and a stable
    run is created and dispatched with the bound actor tokens. ``lease_id`` is the
    non-secret, run-scoped lease identity the dashboard revokes at terminal
    settlement; it is an identifier, never a bearer.
    """

    api_version: typing.Optional[RunCommitResponseApiVersion] = None
    stage: typing.Optional[RunCommitResponseStage] = None
    run_id: str
    status: str
    lease_id: str
    semantic_status: typing.Optional[SemanticPhase] = None
    nickname: typing.Optional[str] = None
    frozen_assignment: typing.Optional[FrozenTeamAssignmentSummary] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
