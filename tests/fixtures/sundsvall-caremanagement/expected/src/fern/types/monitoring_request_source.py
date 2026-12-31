

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MonitoringRequestSource(enum.StrEnum):
    """
    Provenance, defaults to CASEWORKER when omitted. RPA POSTs LIFECARE (with lifecareId) to surface a monitoring read out of Lifecare onto the errand.
    """

    CASEWORKER = "CASEWORKER"
    LIFECARE = "LIFECARE"

    def visit(self, caseworker: typing.Callable[[], T_Result], lifecare: typing.Callable[[], T_Result]) -> T_Result:
        if self is MonitoringRequestSource.CASEWORKER:
            return caseworker()
        if self is MonitoringRequestSource.LIFECARE:
            return lifecare()
