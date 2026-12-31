

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PersonRole(enum.StrEnum):
    """
    Role of the person
    """

    APPLICANT = "APPLICANT"
    CO_APPLICANT = "CO_APPLICANT"

    def visit(self, applicant: typing.Callable[[], T_Result], co_applicant: typing.Callable[[], T_Result]) -> T_Result:
        if self is PersonRole.APPLICANT:
            return applicant()
        if self is PersonRole.CO_APPLICANT:
            return co_applicant()
