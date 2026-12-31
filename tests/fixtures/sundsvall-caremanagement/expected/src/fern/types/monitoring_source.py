

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MonitoringSource(enum.StrEnum):
    """
    Provenance: CASEWORKER for one authored in Draken (RPA mirrors it onto the person in Lifecare), LIFECARE for one read out of Lifecare by RPA and surfaced here on the errand.
    """

    CASEWORKER = "CASEWORKER"
    LIFECARE = "LIFECARE"

    def visit(self, caseworker: typing.Callable[[], T_Result], lifecare: typing.Callable[[], T_Result]) -> T_Result:
        if self is MonitoringSource.CASEWORKER:
            return caseworker()
        if self is MonitoringSource.LIFECARE:
            return lifecare()
