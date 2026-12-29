

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .agent_model_summary import AgentModelSummary
from .cross_run_replace_agent_source import CrossRunReplaceAgentSource
from .fork_at_round_source import ForkAtRoundSource
from .fork_source import ForkSource
from .replace_agent_source import ReplaceAgentSource
from .run_status import RunStatus


class RunSummary(UniversalBaseModel):
    """
    Summary of a single simulation run for the runs list endpoint.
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
    has_evaluation: bool
    evaluation_in_progress: bool
    run_dir: str
    fork_source: typing.Optional[ForkSource] = None
    replace_agent_source: typing.Optional[ReplaceAgentSource] = None
    cross_run_replace_agent_source: typing.Optional[CrossRunReplaceAgentSource] = None
    fork_at_round_source: typing.Optional[ForkAtRoundSource] = None
    models: typing.List[str]
    provider: str
    agent_models: typing.List[AgentModelSummary]
    labels: typing.List[str]
    has_note: bool
    current_round: int
    evaluation_content_hash: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
