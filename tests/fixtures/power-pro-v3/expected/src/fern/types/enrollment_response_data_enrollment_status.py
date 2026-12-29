

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnrollmentResponseDataEnrollmentStatus(enum.StrEnum):
    """
    Overall enrollment state
    """

    ACTIVE = "ACTIVE"
    BETWEEN_CYCLES = "BETWEEN_CYCLES"
    QUIT = "QUIT"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        between_cycles: typing.Callable[[], T_Result],
        quit: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnrollmentResponseDataEnrollmentStatus.ACTIVE:
            return active()
        if self is EnrollmentResponseDataEnrollmentStatus.BETWEEN_CYCLES:
            return between_cycles()
        if self is EnrollmentResponseDataEnrollmentStatus.QUIT:
            return quit()
