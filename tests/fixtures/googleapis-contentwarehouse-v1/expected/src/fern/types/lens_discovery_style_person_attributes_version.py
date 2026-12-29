

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LensDiscoveryStylePersonAttributesVersion(enum.StrEnum):
    VERSION_UNKNOWN = "VERSION_UNKNOWN"
    LOOKNET_PERSON_V2B = "LOOKNET_PERSON_V2B"
    PERSON_INTERPRETATION_V1 = "PERSON_INTERPRETATION_V1"

    def visit(
        self,
        version_unknown: typing.Callable[[], T_Result],
        looknet_person_v2b: typing.Callable[[], T_Result],
        person_interpretation_v1: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LensDiscoveryStylePersonAttributesVersion.VERSION_UNKNOWN:
            return version_unknown()
        if self is LensDiscoveryStylePersonAttributesVersion.LOOKNET_PERSON_V2B:
            return looknet_person_v2b()
        if self is LensDiscoveryStylePersonAttributesVersion.PERSON_INTERPRETATION_V1:
            return person_interpretation_v1()
