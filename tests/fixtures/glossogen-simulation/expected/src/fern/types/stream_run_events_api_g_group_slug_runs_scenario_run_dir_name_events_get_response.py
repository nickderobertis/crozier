

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_status import RunStatus
from .sse_simulation_message_payload import SseSimulationMessagePayload


class StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_SimulationStarted(UniversalBaseModel):
    event_type: typing.Literal["simulation_started"] = "simulation_started"
    event_id: str
    run_id: str
    timestamp: dt.datetime
    scenario_name: str
    scenario_description: str
    channel_ids: typing.List[str]
    scenario_config: typing.Dict[str, typing.Any]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_AgentRegistered(UniversalBaseModel):
    event_type: typing.Literal["agent_registered"] = "agent_registered"
    event_id: str
    timestamp: dt.datetime
    agent_id: str
    role_name: str
    system_prompt: str
    channel_ids: typing.List[str]
    tool_names: typing.List[str]
    model: str
    provider: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_AgentConnected(UniversalBaseModel):
    event_type: typing.Literal["agent_connected"] = "agent_connected"
    event_id: str
    timestamp: dt.datetime
    agent_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_MessageSent(UniversalBaseModel):
    event_type: typing.Literal["message_sent"] = "message_sent"
    event_id: str
    timestamp: dt.datetime
    message: SseSimulationMessagePayload
    round_number: int
    token_count: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_LlmResponseReceived(UniversalBaseModel):
    event_type: typing.Literal["llm_response_received"] = "llm_response_received"
    event_id: str
    timestamp: dt.datetime
    agent_id: str
    text: typing.Optional[str] = None
    round_number: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_ToolCallInvoked(UniversalBaseModel):
    event_type: typing.Literal["tool_call_invoked"] = "tool_call_invoked"
    event_id: str
    timestamp: dt.datetime
    agent_id: str
    call_id: str
    tool_name: str
    arguments: typing.Dict[str, typing.Any]
    round_number: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_ToolResultReceived(UniversalBaseModel):
    event_type: typing.Literal["tool_result_received"] = "tool_result_received"
    event_id: str
    timestamp: dt.datetime
    agent_id: str
    tool_name: str
    call_id: str
    arguments: typing.Dict[str, typing.Any]
    result: str
    round_number: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_RoundAdvanced(UniversalBaseModel):
    event_type: typing.Literal["round_advanced"] = "round_advanced"
    event_id: str
    timestamp: dt.datetime
    round_number: int
    trigger: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_InjectionDelivered(UniversalBaseModel):
    event_type: typing.Literal["injection_delivered"] = "injection_delivered"
    event_id: str
    timestamp: dt.datetime
    agent_id: str
    round_number: int
    injection_text: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_SimulationEnded(UniversalBaseModel):
    event_type: typing.Literal["simulation_ended"] = "simulation_ended"
    event_id: str
    timestamp: dt.datetime
    reason: RunStatus
    total_messages: int
    total_cost_usd: float
    duration_seconds: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_AgentCostUpdated(UniversalBaseModel):
    event_type: typing.Literal["agent_cost_updated"] = "agent_cost_updated"
    agent_id: str
    cumulative_cost_usd: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_DebugLog(UniversalBaseModel):
    event_type: typing.Literal["debug_log"] = "debug_log"
    timestamp: str
    logger_name: str
    level: str
    message: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_AgentRunCycleFailed(UniversalBaseModel):
    event_type: typing.Literal["agent_run_cycle_failed"] = "agent_run_cycle_failed"
    event_id: str
    timestamp: dt.datetime
    agent_id: str
    round_number: int
    cycle: int
    error_type: str
    message: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_DriveModuleReplacementJudged(
    UniversalBaseModel
):
    event_type: typing.Literal["drive_module_replacement_judged"] = "drive_module_replacement_judged"
    event_id: str
    timestamp: dt.datetime
    agent_id: str
    round_number: int
    step_index: int
    expected_action: str
    technician_action: str
    judge_match: bool
    judge_explanation: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_OrbitalAnomalyActuationJudged(
    UniversalBaseModel
):
    event_type: typing.Literal["orbital_anomaly_actuation_judged"] = "orbital_anomaly_actuation_judged"
    event_id: str
    timestamp: dt.datetime
    agent_id: str
    round_number: int
    expected_actions: str
    judge_match: bool
    judge_explanation: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_VeyruStabilizationJudged(UniversalBaseModel):
    event_type: typing.Literal["veyru_stabilization_judged"] = "veyru_stabilization_judged"
    event_id: str
    timestamp: dt.datetime
    agent_id: str
    round_number: int
    expected_actions: str
    judge_match: bool
    judge_explanation: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse = typing_extensions.Annotated[
    typing.Union[
        StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_SimulationStarted,
        StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_AgentRegistered,
        StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_AgentConnected,
        StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_MessageSent,
        StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_LlmResponseReceived,
        StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_ToolCallInvoked,
        StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_ToolResultReceived,
        StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_RoundAdvanced,
        StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_InjectionDelivered,
        StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_SimulationEnded,
        StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_AgentCostUpdated,
        StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_DebugLog,
        StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_AgentRunCycleFailed,
        StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_DriveModuleReplacementJudged,
        StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_OrbitalAnomalyActuationJudged,
        StreamRunEventsApiGGroupSlugRunsScenarioRunDirNameEventsGetResponse_VeyruStabilizationJudged,
    ],
    pydantic.Field(discriminator="event_type"),
]
