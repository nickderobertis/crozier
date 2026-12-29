

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FeasibilityStatus(enum.StrEnum):
    YES = "Yes"
    NO = "No"
    MAYBE = "Maybe"
    YES_WITH_REVISION = "Yes, with Revision"

    def visit(
        self,
        yes: typing.Callable[[], T_Result],
        no: typing.Callable[[], T_Result],
        maybe: typing.Callable[[], T_Result],
        yes_with_revision: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FeasibilityStatus.YES:
            return yes()
        if self is FeasibilityStatus.NO:
            return no()
        if self is FeasibilityStatus.MAYBE:
            return maybe()
        if self is FeasibilityStatus.YES_WITH_REVISION:
            return yes_with_revision()
