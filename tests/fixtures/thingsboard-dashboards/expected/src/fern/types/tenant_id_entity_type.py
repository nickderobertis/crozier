

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TenantIdEntityType(enum.StrEnum):
    """
    string
    """

    TENANT = "TENANT"

    def visit(self, tenant: typing.Callable[[], T_Result]) -> T_Result:
        if self is TenantIdEntityType.TENANT:
            return tenant()
