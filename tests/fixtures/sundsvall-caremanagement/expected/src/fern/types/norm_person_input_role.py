

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NormPersonInputRole(enum.StrEnum):
    """
    The role of the household member
    """

    APPLICANT = "APPLICANT"
    CO_APPLICANT = "CO_APPLICANT"
    CHILD = "CHILD"

    def visit(
        self,
        applicant: typing.Callable[[], T_Result],
        co_applicant: typing.Callable[[], T_Result],
        child: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NormPersonInputRole.APPLICANT:
            return applicant()
        if self is NormPersonInputRole.CO_APPLICANT:
            return co_applicant()
        if self is NormPersonInputRole.CHILD:
            return child()
