

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .config_compaction_max_context import ConfigCompactionMaxContext


class ConfigCompaction(UniversalBaseModel):
    auto: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable automatic compaction when context is full (default: true)
    """

    prune: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable pruning of old tool outputs (default: true)
    """

    tail_turns: typing.Optional[int] = pydantic.Field(default=None)
    """
    Deprecated compatibility setting. Projected compaction now keeps only whole API rounds that arrive while compaction is running.
    """

    preserve_recent_tokens: typing.Optional[int] = pydantic.Field(default=None)
    """
    Deprecated compatibility setting. Compression-time API rounds now use a fixed 40000-token hard budget.
    """

    reserved: typing.Optional[int] = pydantic.Field(default=None)
    """
    Token buffer for compaction. Leaves enough window to avoid overflow during compaction (default: up to 33000, capped by the model's maximum output).
    """

    max_context: typing.Optional[ConfigCompactionMaxContext] = pydantic.Field(default=None)
    """
    Compact earlier than the model window. A token count (300000), a shorthand string ("300K", "1M", "50%"), or a map keyed by "<providerID>/<modelID>" with wildcards ("openai/gpt-5*"). Always clamped to the model's real window — it can only lower the compaction trigger, never raise it. 0 means no budget.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
