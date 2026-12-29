

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CrossRunReplaceAgentSource(UniversalBaseModel):
    """
    Provenance for a run created via the cross-run replace-agent endpoint.

    ``source_a_run_id`` is the target run whose timeline was modified.
    ``source_b_run_id`` is the run the imported agent came from.
    ``source_b_round_end`` is the last Sim B round whose events fed
    into the imported agent's history.
    """

    source_a_run_id: str
    source_b_run_id: str
    after_round: int
    source_b_round_end: int
    target_event_id: str
    replaced_agent_id: str
    imported_model: str
    imported_provider: str
    replaced_at: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
