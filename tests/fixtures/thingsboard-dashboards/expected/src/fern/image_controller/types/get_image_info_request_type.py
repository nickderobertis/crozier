

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetImageInfoRequestType(enum.StrEnum):
    TENANT = "tenant"
    SYSTEM = "system"

    def visit(self, tenant: typing.Callable[[], T_Result], system: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetImageInfoRequestType.TENANT:
            return tenant()
        if self is GetImageInfoRequestType.SYSTEM:
            return system()
