

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ApplicationKeyMode(enum.StrEnum):
    """
    Describe the which mode Application Mapped.
    """

    MAPPED = "MAPPED"
    CREATED = "CREATED"

    def visit(self, mapped: typing.Callable[[], T_Result], created: typing.Callable[[], T_Result]) -> T_Result:
        if self is ApplicationKeyMode.MAPPED:
            return mapped()
        if self is ApplicationKeyMode.CREATED:
            return created()
