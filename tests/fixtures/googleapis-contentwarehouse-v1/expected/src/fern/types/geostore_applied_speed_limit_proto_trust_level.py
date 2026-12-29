

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreAppliedSpeedLimitProtoTrustLevel(enum.StrEnum):
    """
    The level of trust we have in this speed limit value.
    """

    SPEED_LIMIT_TRUST_LEVEL_UNKNOWN = "SPEED_LIMIT_TRUST_LEVEL_UNKNOWN"
    LOW_QUALITY = "LOW_QUALITY"
    HIGH_QUALITY = "HIGH_QUALITY"
    EXACT = "EXACT"

    def visit(
        self,
        speed_limit_trust_level_unknown: typing.Callable[[], T_Result],
        low_quality: typing.Callable[[], T_Result],
        high_quality: typing.Callable[[], T_Result],
        exact: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreAppliedSpeedLimitProtoTrustLevel.SPEED_LIMIT_TRUST_LEVEL_UNKNOWN:
            return speed_limit_trust_level_unknown()
        if self is GeostoreAppliedSpeedLimitProtoTrustLevel.LOW_QUALITY:
            return low_quality()
        if self is GeostoreAppliedSpeedLimitProtoTrustLevel.HIGH_QUALITY:
            return high_quality()
        if self is GeostoreAppliedSpeedLimitProtoTrustLevel.EXACT:
            return exact()
