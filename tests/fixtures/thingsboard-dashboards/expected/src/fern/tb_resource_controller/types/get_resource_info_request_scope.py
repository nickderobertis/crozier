

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetResourceInfoRequestScope(enum.StrEnum):
    SYSTEM = "system"
    TENANT = "tenant"

    def visit(self, system: typing.Callable[[], T_Result], tenant: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetResourceInfoRequestScope.SYSTEM:
            return system()
        if self is GetResourceInfoRequestScope.TENANT:
            return tenant()
