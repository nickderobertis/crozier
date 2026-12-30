

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Seniority(enum.StrEnum):
    JUNIOR = "junior"
    MID = "mid"
    SENIOR = "senior"
    LEAD = "lead"
    PRINCIPAL = "principal"
    MANAGER = "manager"

    def visit(
        self,
        junior: typing.Callable[[], T_Result],
        mid: typing.Callable[[], T_Result],
        senior: typing.Callable[[], T_Result],
        lead: typing.Callable[[], T_Result],
        principal: typing.Callable[[], T_Result],
        manager: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Seniority.JUNIOR:
            return junior()
        if self is Seniority.MID:
            return mid()
        if self is Seniority.SENIOR:
            return senior()
        if self is Seniority.LEAD:
            return lead()
        if self is Seniority.PRINCIPAL:
            return principal()
        if self is Seniority.MANAGER:
            return manager()
