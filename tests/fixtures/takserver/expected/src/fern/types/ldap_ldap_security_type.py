

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LdapLdapSecurityType(enum.StrEnum):
    NONE = "NONE"
    SIMPLE = "SIMPLE"

    def visit(self, none: typing.Callable[[], T_Result], simple: typing.Callable[[], T_Result]) -> T_Result:
        if self is LdapLdapSecurityType.NONE:
            return none()
        if self is LdapLdapSecurityType.SIMPLE:
            return simple()
