

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .approval_status import ApprovalStatus
from .clarification_request import ClarificationRequest
from .frozen_team_assignment_summary import FrozenTeamAssignmentSummary
from .provider_condition import ProviderCondition
from .repair_status import RepairStatus
from .role_state import RoleState
from .run_status_response_api_version import RunStatusResponseApiVersion
from .semantic_phase import SemanticPhase
from .thread_status import ThreadStatus
from .topology_position import TopologyPosition


class RunStatusResponse(UniversalBaseModel):
    """
    The authoritative recovery snapshot for a run.

    Designed as the read a restarted A2A resumes or reports a run from: topology
    position, per-role state, and the engine proposal/changeset ids the run has
    produced, plus the checkpoint cursor and repair posture. Non-authoritative
    SSE progress frames may be lost freely; this snapshot is the source of truth.
    """

    api_version: typing.Optional[RunStatusResponseApiVersion] = None
    run_id: str
    status: ThreadStatus
    semantic_phase: SemanticPhase
    feature_tag: typing.Optional[str] = None
    authoring_session_id: typing.Optional[str] = None
    topology: TopologyPosition
    roles: typing.Optional[typing.List[RoleState]] = None
    proposal_ids: typing.Optional[typing.List[str]] = None
    changeset_ids: typing.Optional[typing.List[str]] = None
    approval_status: typing.Optional[ApprovalStatus] = None
    approval_request_id: typing.Optional[str] = None
    checkpoint_id: typing.Optional[str] = None
    last_sequence: typing.Optional[int] = None
    repair_status: typing.Optional[RepairStatus] = None
    execution_readiness: typing.Optional[RepairStatus] = None
    degraded_reasons: typing.Optional[typing.List[str]] = None
    failure_reason: typing.Optional[str] = None
    provider_condition: typing.Optional[ProviderCondition] = None
    repair_reason: typing.Optional[str] = None
    frozen_assignment: typing.Optional[FrozenTeamAssignmentSummary] = None
    lease_id: typing.Optional[str] = None
    reservation_id: typing.Optional[str] = None
    pending_clarification: typing.Optional[ClarificationRequest] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
