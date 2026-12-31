

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LocationRuleType(enum.StrEnum):
    """
    The type of location rule to be applied.
    Allow: items at `conditions.from_location` can only move to `conditions.to_location` and locations allowed in other `allow` rules (destination whitelist).
    Disallow: items at `conditions.from_location` cannot be moved to `conditions.to_location` and locations disallowed in other `disallow` rules (destination blacklist).
    Disappeared: items disappearing at `conditions.from_location` will be moved to `parameters.location` after `parameters.time_s` seconds.
    Debounce: items moves from `conditions.from_location` (and optionally to `conditions.to_location`) will be debounced with a period of `parameters.time_s` seconds, for a maximum of `parameters.max_periods` periods.
    """

    ALLOW = "allow"
    DISALLOW = "disallow"
    DISAPPEARED = "disappeared"
    DEBOUNCE = "debounce"

    def visit(
        self,
        allow: typing.Callable[[], T_Result],
        disallow: typing.Callable[[], T_Result],
        disappeared: typing.Callable[[], T_Result],
        debounce: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LocationRuleType.ALLOW:
            return allow()
        if self is LocationRuleType.DISALLOW:
            return disallow()
        if self is LocationRuleType.DISAPPEARED:
            return disappeared()
        if self is LocationRuleType.DEBOUNCE:
            return debounce()
