

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CaseMappingSystem(enum.StrEnum):
    """
    System type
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
        if self is CaseMappingSystem.BYGGR:
            return byggr()
        if self is CaseMappingSystem.ECOS:
            return ecos()
        if self is CaseMappingSystem.CASE_DATA:
            return case_data()
        if self is CaseMappingSystem.ALKT:
            return alkt()
        if self is CaseMappingSystem.EDPFUTURE:
            return edpfuture()
