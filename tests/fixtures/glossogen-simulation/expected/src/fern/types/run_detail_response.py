

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .agent_detail import AgentDetail
from .agent_run_cycle_failed_entry import AgentRunCycleFailedEntry
from .agent_swap_event_dto import AgentSwapEventDto
from .channel_message import ChannelMessage
from .context_compaction_event_dto import ContextCompactionEventDto
from .cross_run_replace_agent_source import CrossRunReplaceAgentSource
from .derived_run_reference import DerivedRunReference
from .eval_report_response import EvalReportResponse
from .fork_at_round_source import ForkAtRoundSource
from .fork_source import ForkSource
from .reasoning_entry import ReasoningEntry
from .replace_agent_source import ReplaceAgentSource
from .round_ending import RoundEnding
from .round_injection import RoundInjection
from .round_result import RoundResult
from .run_detail_response_scenario_extras import RunDetailResponseScenarioExtras
from .run_status import RunStatus
from .tool_use_entry import ToolUseEntry


class RunDetailResponse(UniversalBaseModel):
    """
    Full detail of a simulation run including agents, messages, and evaluation.
    """

    run_id: str
    scenario_name: str
    scenario_description: str
    scenario_config: typing.Dict[str, typing.Any]
    timestamp: dt.datetime
    total_messages: int
    total_cost_usd: float
    duration_seconds: float
    status: RunStatus
    channel_ids: typing.List[str]
    primary_channel_ids: typing.List[str]
    provider: str
    agents: typing.List[AgentDetail]
    agent_swap_events: typing.List[AgentSwapEventDto]
    context_compaction_events: typing.List[ContextCompactionEventDto]
    messages: typing.List[ChannelMessage]
    reasoning: typing.List[ReasoningEntry]
    tool_use: typing.List[ToolUseEntry]
    run_cycle_failures: typing.List[AgentRunCycleFailedEntry]
    evaluation: typing.Optional[EvalReportResponse] = None
    evaluation_in_progress: bool
    has_eval_log_file: bool
    fork_source: typing.Optional[ForkSource] = None
    replace_agent_source: typing.Optional[ReplaceAgentSource] = None
    cross_run_replace_agent_source: typing.Optional[CrossRunReplaceAgentSource] = None
    fork_at_round_source: typing.Optional[ForkAtRoundSource] = None
    children: typing.List[DerivedRunReference]
    labels: typing.List[str]
    note: typing.Optional[str] = None
    round_endings: typing.List[RoundEnding]
    round_results: typing.List[RoundResult]
    round_injections: typing.List[RoundInjection]
    scenario_extras: typing.Optional[RunDetailResponseScenarioExtras] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
