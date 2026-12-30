

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InputAuth(enum.StrEnum):
    LDAP = "LDAP"
    FILE = "FILE"
    ANONYMOUS = "ANONYMOUS"
    X509 = "X_509"

    def visit(
        self,
        ldap: typing.Callable[[], T_Result],
        file: typing.Callable[[], T_Result],
        anonymous: typing.Callable[[], T_Result],
        x509: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InputAuth.LDAP:
            return ldap()
        if self is InputAuth.FILE:
            return file()
        if self is InputAuth.ANONYMOUS:
            return anonymous()
        if self is InputAuth.X509:
            return x509()
