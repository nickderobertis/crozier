

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CaseStatusDtoSystem(enum.StrEnum):
    """
    The system type
    """

    BYGGR = "BYGGR"
    ECOS = "ECOS"
    CASE_DATA = "CASE_DATA"
    ALKT = "ALKT"
    EDPFUTURE = "EDPFUTURE"

    def visit(
        self,
        byggr: typing.Callable[[], T_Result],
        ecos: typing.Callable[[], T_Result],
        case_data: typing.Callable[[], T_Result],
        alkt: typing.Callable[[], T_Result],
        edpfuture: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CaseStatusDtoSystem.BYGGR:
            return byggr()
        if self is CaseStatusDtoSystem.ECOS:
            return ecos()
        if self is CaseStatusDtoSystem.CASE_DATA:
            return case_data()
        if self is CaseStatusDtoSystem.ALKT:
            return alkt()
        if self is CaseStatusDtoSystem.EDPFUTURE:
            return edpfuture()
