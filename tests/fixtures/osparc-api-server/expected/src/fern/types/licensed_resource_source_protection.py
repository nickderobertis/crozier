

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LicensedResourceSourceProtection(enum.StrEnum):
    CODE = "Code"
    PAY_PAL = "PayPal"

    def visit(self, code: typing.Callable[[], T_Result], pay_pal: typing.Callable[[], T_Result]) -> T_Result:
        if self is LicensedResourceSourceProtection.CODE:
            return code()
        if self is LicensedResourceSourceProtection.PAY_PAL:
            return pay_pal()
