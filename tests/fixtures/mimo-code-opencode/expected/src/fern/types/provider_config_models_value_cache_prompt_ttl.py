

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProviderConfigModelsValueCachePromptTtl(enum.StrEnum):
    """
    Prompt-cache breakpoint TTL for Anthropic/OpenRouter. '1h' keeps the cached prefix alive for one hour (2x write cost) instead of the 5m default. Ignored by providers whose SDK doesn't support a cache TTL.
    """

    FIVE_M = "5m"
    ONE_H = "1h"

    def visit(self, five_m: typing.Callable[[], T_Result], one_h: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProviderConfigModelsValueCachePromptTtl.FIVE_M:
            return five_m()
        if self is ProviderConfigModelsValueCachePromptTtl.ONE_H:
            return one_h()
