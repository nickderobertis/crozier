

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .config_checkpoint_push_caps import ConfigCheckpointPushCaps


class ConfigCheckpoint(UniversalBaseModel):
    thresholds: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Context fill thresholds that trigger checkpoint writes. Strings may be percentages ("40%"), absolute tokens ("100K", "1.5M"), or mixed ("100K", "50%"). Each threshold must be <= window - 20K reserved. Default: ["40%", "60%", "80%"].
    """

    reserved: typing.Optional[int] = pydantic.Field(default=None)
    """
    Token buffer reserved for checkpoint operations. Default: 20000.
    """

    fork: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to fork the parent agent's message prefix into the writer session for prefix-cache reuse. Requires provider cache-breakpoint support. Default: true.
    """

    push_caps: typing.Optional[ConfigCheckpointPushCaps] = pydantic.Field(default=None)
    """
    Per-section token caps for rebuild context (renderRebuildContext). Each section is loaded up to its cap so the rebuild stays within a predictable budget.
    """

    task_archive_days: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of days after task done/abandoned before it's filtered out of `list({include_archived: false})`. Rows are NOT deleted — see v9 for true GC. Default: 7.
    """

    task_cleanup_days: typing.Optional[int] = pydantic.Field(default=None)
    """
    [deprecated] Alias for task_archive_days. Will be removed in v9.
    """

    memory_reconcile_on_search: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to reconcile memory state on search operations. Default: true.
    """

    memory_search_score_floor: typing.Optional[float] = pydantic.Field(default=None)
    """
    Relative BM25 floor for memory.search (OR-joined query): keep results scoring >= this fraction of the top hit, dropping common-word-only noise. The #1 result is always kept. Default: 0.15. Set 0 to keep all matches.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
