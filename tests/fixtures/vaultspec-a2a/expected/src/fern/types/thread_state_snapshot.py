

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .agent_snapshot import AgentSnapshot
from .artifact_snapshot import ArtifactSnapshot
from .clarification_request_snapshot import ClarificationRequestSnapshot
from .execution_task_snapshot import ExecutionTaskSnapshot
from .message_snapshot import MessageSnapshot
from .permission_snapshot import PermissionSnapshot
from .plan_entry import PlanEntry
from .thread_status import ThreadStatus
from .tool_call_snapshot import ToolCallSnapshot


class ThreadStateSnapshot(UniversalBaseModel):
    """
    Complete thread state for reconnection replay.

    The client fetches this via REST, notes ``last_sequence``, then
    discards any WebSocket events with ``sequence <= last_sequence``.
    """

    thread_id: str
    status: ThreadStatus
    messages: typing.Optional[typing.List[MessageSnapshot]] = None
    tool_calls: typing.Optional[typing.List[ToolCallSnapshot]] = None
    pending_permissions: typing.Optional[typing.List[PermissionSnapshot]] = None
    pending_clarification: typing.Optional[ClarificationRequestSnapshot] = None
    artifacts: typing.Optional[typing.List[ArtifactSnapshot]] = None
    plan: typing.Optional[typing.List[PlanEntry]] = None
    agents: typing.Optional[typing.List[AgentSnapshot]] = None
    model_assignment_digest: typing.Optional[str] = None
    last_sequence: int
    checkpoint_id: typing.Optional[str] = None
    checkpoint_created_at: typing.Optional[dt.datetime] = None
    checkpoint_parent_id: typing.Optional[str] = None
    checkpoint_source: typing.Optional[str] = None
    checkpoint_step: typing.Optional[int] = None
    checkpoint_updated_channels: typing.Optional[typing.List[str]] = None
    pending_write_channels: typing.Optional[typing.List[str]] = None
    pending_write_count: typing.Optional[int] = None
    history_depth: typing.Optional[int] = None
    next_nodes: typing.Optional[typing.List[str]] = None
    task_count: typing.Optional[int] = None
    pending_interrupt_count: typing.Optional[int] = None
    execution_tasks: typing.Optional[typing.List[ExecutionTaskSnapshot]] = None
    snapshot_complete: typing.Optional[bool] = None
    degraded_reasons: typing.Optional[typing.List[str]] = None
    replay_status: typing.Optional[str] = None
    repair_status: typing.Optional[str] = None
    execution_readiness: typing.Optional[str] = None
    pause_cause: typing.Optional[str] = None
    approval_status: typing.Optional[str] = None
    approval_request_id: typing.Optional[str] = None
    failure_reason: typing.Optional[str] = None
    provider_condition: typing.Optional[str] = None
    repair_reason: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
