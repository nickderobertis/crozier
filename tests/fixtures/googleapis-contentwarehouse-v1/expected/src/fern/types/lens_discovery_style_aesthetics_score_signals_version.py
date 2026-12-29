

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LensDiscoveryStyleAestheticsScoreSignalsVersion(enum.StrEnum):
    VERSION_UNKNOWN = "VERSION_UNKNOWN"
    AESTHETICS_V1 = "AESTHETICS_V1"
    AESTHETICS_V2 = "AESTHETICS_V2"

    def visit(
        self,
        version_unknown: typing.Callable[[], T_Result],
        aesthetics_v1: typing.Callable[[], T_Result],
        aesthetics_v2: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LensDiscoveryStyleAestheticsScoreSignalsVersion.VERSION_UNKNOWN:
            return version_unknown()
        if self is LensDiscoveryStyleAestheticsScoreSignalsVersion.AESTHETICS_V1:
            return aesthetics_v1()
        if self is LensDiscoveryStyleAestheticsScoreSignalsVersion.AESTHETICS_V2:
            return aesthetics_v2()
