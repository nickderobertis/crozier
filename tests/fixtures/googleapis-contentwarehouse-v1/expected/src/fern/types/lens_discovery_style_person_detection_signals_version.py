

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LensDiscoveryStylePersonDetectionSignalsVersion(enum.StrEnum):
    VERSION_UNKNOWN = "VERSION_UNKNOWN"
    FASTER_RCNN = "FASTER_RCNN"
    PERSON_INTERPRETATION_V1 = "PERSON_INTERPRETATION_V1"

    def visit(
        self,
        version_unknown: typing.Callable[[], T_Result],
        faster_rcnn: typing.Callable[[], T_Result],
        person_interpretation_v1: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LensDiscoveryStylePersonDetectionSignalsVersion.VERSION_UNKNOWN:
            return version_unknown()
        if self is LensDiscoveryStylePersonDetectionSignalsVersion.FASTER_RCNN:
            return faster_rcnn()
        if self is LensDiscoveryStylePersonDetectionSignalsVersion.PERSON_INTERPRETATION_V1:
            return person_interpretation_v1()
