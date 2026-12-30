

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AccountCountryOrDefault(enum.StrEnum):
    """
    ~
    """

    US = "US"
    CA = "CA"

    def visit(self, us: typing.Callable[[], T_Result], ca: typing.Callable[[], T_Result]) -> T_Result:
        if self is AccountCountryOrDefault.US:
            return us()
        if self is AccountCountryOrDefault.CA:
            return ca()
