

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostorePedestrianCrossingProtoCrossingType(enum.StrEnum):
    """
    Crossing type is used as a restriction and can also be used for rendering.
    """

    UNKNOWN = "UNKNOWN"
    CROSSABLE = "CROSSABLE"
    UNMARKED_CROSSING = "UNMARKED_CROSSING"
    MARKED_CROSSING = "MARKED_CROSSING"
    UNCROSSABLE = "UNCROSSABLE"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        crossable: typing.Callable[[], T_Result],
        unmarked_crossing: typing.Callable[[], T_Result],
        marked_crossing: typing.Callable[[], T_Result],
        uncrossable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostorePedestrianCrossingProtoCrossingType.UNKNOWN:
            return unknown()
        if self is GeostorePedestrianCrossingProtoCrossingType.CROSSABLE:
            return crossable()
        if self is GeostorePedestrianCrossingProtoCrossingType.UNMARKED_CROSSING:
            return unmarked_crossing()
        if self is GeostorePedestrianCrossingProtoCrossingType.MARKED_CROSSING:
            return marked_crossing()
        if self is GeostorePedestrianCrossingProtoCrossingType.UNCROSSABLE:
            return uncrossable()
