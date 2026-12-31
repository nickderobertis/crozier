

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListTenantDestinationAttemptsRequestDir(enum.StrEnum):
    ASC = "asc"
    DESC = "desc"

    def visit(self, asc: typing.Callable[[], T_Result], desc: typing.Callable[[], T_Result]) -> T_Result:
        if self is ListTenantDestinationAttemptsRequestDir.ASC:
            return asc()
        if self is ListTenantDestinationAttemptsRequestDir.DESC:
            return desc()
