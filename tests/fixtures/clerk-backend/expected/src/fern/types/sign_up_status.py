

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SignUpStatus(enum.StrEnum):
    MISSING_REQUIREMENTS = "missing_requirements"
    COMPLETE = "complete"
    ABANDONED = "abandoned"

    def visit(
        self,
        missing_requirements: typing.Callable[[], T_Result],
        complete: typing.Callable[[], T_Result],
        abandoned: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SignUpStatus.MISSING_REQUIREMENTS:
            return missing_requirements()
        if self is SignUpStatus.COMPLETE:
            return complete()
        if self is SignUpStatus.ABANDONED:
            return abandoned()
