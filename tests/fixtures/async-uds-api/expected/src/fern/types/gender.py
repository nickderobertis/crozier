

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Gender(enum.StrEnum):
    """
    Gender.
    """

    MALE = "MALE"
    FEMALE = "FEMALE"
    NOT_SPECIFIED = "NOT_SPECIFIED"

    def visit(
        self,
        male: typing.Callable[[], T_Result],
        female: typing.Callable[[], T_Result],
        not_specified: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Gender.MALE:
            return male()
        if self is Gender.FEMALE:
            return female()
        if self is Gender.NOT_SPECIFIED:
            return not_specified()
