

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SseAgentCostUpdated(UniversalBaseModel):
    """
    SSE event carrying an agent's cumulative cost after each run cycle.

    Transient — not persisted to JSONL. The final total arrives in
    ``SSESimulationEnded``.
    """

    agent_id: str
    cumulative_cost_usd: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
