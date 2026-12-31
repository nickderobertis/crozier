

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Phases(enum.StrEnum):
    BUSINESS_SETUP = "BUSINESS_SETUP"
    TECHNICAL_SETUP = "TECHNICAL_SETUP"

    def visit(
        self, business_setup: typing.Callable[[], T_Result], technical_setup: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is Phases.BUSINESS_SETUP:
            return business_setup()
        if self is Phases.TECHNICAL_SETUP:
            return technical_setup()
