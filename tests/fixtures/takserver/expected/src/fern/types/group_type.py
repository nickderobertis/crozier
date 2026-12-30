

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GroupType(enum.StrEnum):
    LDAP = "LDAP"
    SYSTEM = "SYSTEM"

    def visit(self, ldap: typing.Callable[[], T_Result], system: typing.Callable[[], T_Result]) -> T_Result:
        if self is GroupType.LDAP:
            return ldap()
        if self is GroupType.SYSTEM:
            return system()
