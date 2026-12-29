

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ReplaceAgentSource(UniversalBaseModel):
    """
    Provenance for a run created via the replace-agent endpoint.

    Rounds 1..``after_round`` stay complete and the replacement agent
    enters round ``after_round + 1``. ``target_event_id`` is the resolved
    anchor inside the source run's JSONL event log, kept for traceability.
    """

    source_run_id: str
    after_round: int
    target_event_id: str
    replaced_agent_id: str
    replacement_model: str
    replacement_provider: str
    replaced_at: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
