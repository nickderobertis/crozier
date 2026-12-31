

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PlanningPerson(enum.StrEnum):
    """
    Which person the planning concerns
    """

    APPLICANT = "APPLICANT"
    CO_APPLICANT = "CO_APPLICANT"

    def visit(self, applicant: typing.Callable[[], T_Result], co_applicant: typing.Callable[[], T_Result]) -> T_Result:
        if self is PlanningPerson.APPLICANT:
            return applicant()
        if self is PlanningPerson.CO_APPLICANT:
            return co_applicant()
