

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingSignalAggregatorUrlPatternSignalsPriorSignalPriorSignalId(enum.StrEnum):
    PRIOR_SIGNAL_PAGERANK = "PRIOR_SIGNAL_PAGERANK"
    PRIOR_SIGNAL_PATTERN = "PRIOR_SIGNAL_PATTERN"
    PRIOR_SIGNAL_REGEXP_PATTERN = "PRIOR_SIGNAL_REGEXP_PATTERN"
    PRIOR_SIGNAL_CLICKRANK = "PRIOR_SIGNAL_CLICKRANK"
    PRIOR_SIGNAL_LENGTH = "PRIOR_SIGNAL_LENGTH"
    PRIOR_SIGNAL_SIBYL = "PRIOR_SIGNAL_SIBYL"
    PRIOR_SIGNAL_TENSORFLOW = "PRIOR_SIGNAL_TENSORFLOW"

    def visit(
        self,
        prior_signal_pagerank: typing.Callable[[], T_Result],
        prior_signal_pattern: typing.Callable[[], T_Result],
        prior_signal_regexp_pattern: typing.Callable[[], T_Result],
        prior_signal_clickrank: typing.Callable[[], T_Result],
        prior_signal_length: typing.Callable[[], T_Result],
        prior_signal_sibyl: typing.Callable[[], T_Result],
        prior_signal_tensorflow: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingSignalAggregatorUrlPatternSignalsPriorSignalPriorSignalId.PRIOR_SIGNAL_PAGERANK:
            return prior_signal_pagerank()
        if self is IndexingSignalAggregatorUrlPatternSignalsPriorSignalPriorSignalId.PRIOR_SIGNAL_PATTERN:
            return prior_signal_pattern()
        if self is IndexingSignalAggregatorUrlPatternSignalsPriorSignalPriorSignalId.PRIOR_SIGNAL_REGEXP_PATTERN:
            return prior_signal_regexp_pattern()
        if self is IndexingSignalAggregatorUrlPatternSignalsPriorSignalPriorSignalId.PRIOR_SIGNAL_CLICKRANK:
            return prior_signal_clickrank()
        if self is IndexingSignalAggregatorUrlPatternSignalsPriorSignalPriorSignalId.PRIOR_SIGNAL_LENGTH:
            return prior_signal_length()
        if self is IndexingSignalAggregatorUrlPatternSignalsPriorSignalPriorSignalId.PRIOR_SIGNAL_SIBYL:
            return prior_signal_sibyl()
        if self is IndexingSignalAggregatorUrlPatternSignalsPriorSignalPriorSignalId.PRIOR_SIGNAL_TENSORFLOW:
            return prior_signal_tensorflow()
