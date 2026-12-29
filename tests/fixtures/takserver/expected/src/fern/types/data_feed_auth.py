

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DataFeedAuth(enum.StrEnum):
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
        if self is DataFeedAuth.LDAP:
            return ldap()
        if self is DataFeedAuth.FILE:
            return file()
        if self is DataFeedAuth.ANONYMOUS:
            return anonymous()
        if self is DataFeedAuth.X509:
            return x509()
