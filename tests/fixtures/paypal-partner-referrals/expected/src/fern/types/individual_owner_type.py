

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndividualOwnerType(enum.StrEnum):
    """
    Role of the person party played in the account.
    """

    PRIMARY = "PRIMARY"

    def visit(self, primary: typing.Callable[[], T_Result]) -> T_Result:
        if self is IndividualOwnerType.PRIMARY:
            return primary()
