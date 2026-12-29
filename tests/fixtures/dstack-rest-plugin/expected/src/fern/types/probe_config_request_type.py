

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProbeConfigRequestType(enum.StrEnum):
    """
    The probe type. Must be `http`
    """

    HTTP = "http"

    def visit(self, http: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProbeConfigRequestType.HTTP:
            return http()
