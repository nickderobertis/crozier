

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LdapStyle(enum.StrEnum):
    AD = "AD"
    DS = "DS"

    def visit(self, ad: typing.Callable[[], T_Result], ds: typing.Callable[[], T_Result]) -> T_Result:
        if self is LdapStyle.AD:
            return ad()
        if self is LdapStyle.DS:
            return ds()
