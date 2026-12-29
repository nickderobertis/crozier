

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AdmissionState(enum.StrEnum):
    """
    Completed-turn admission evidence for an execution lane.
    """

    ADMITTED = "admitted"
    NOT_ADMITTED = "not_admitted"
    UNKNOWN = "unknown"

    def visit(
        self,
        admitted: typing.Callable[[], T_Result],
        not_admitted: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AdmissionState.ADMITTED:
            return admitted()
        if self is AdmissionState.NOT_ADMITTED:
            return not_admitted()
        if self is AdmissionState.UNKNOWN:
            return unknown()
