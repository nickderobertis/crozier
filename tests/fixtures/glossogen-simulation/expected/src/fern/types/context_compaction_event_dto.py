

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ContextCompactionEventDto(UniversalBaseModel):
    """
    One provider-native history compaction, surfaced for the run viewer.

    Each ``ContextCompacted`` event in the run's JSONL becomes one DTO. The FE
    renders a per-agent marker at ``round_number``. ``summary_text`` carries the
    provider's readable summary when available (Anthropic); it is empty when the
    provider stores the summary encrypted server-side (OpenAI), in which case
    ``summary_char_count`` is 0.
    """

    agent_id: str
    round_number: int
    timestamp: dt.datetime
    provider_name: str
    summary_char_count: int
    summary_text: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
