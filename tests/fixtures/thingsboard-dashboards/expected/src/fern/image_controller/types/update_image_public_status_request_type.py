

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateImagePublicStatusRequestType(enum.StrEnum):
    TENANT = "tenant"
    SYSTEM = "system"

    def visit(self, tenant: typing.Callable[[], T_Result], system: typing.Callable[[], T_Result]) -> T_Result:
        if self is UpdateImagePublicStatusRequestType.TENANT:
            return tenant()
        if self is UpdateImagePublicStatusRequestType.SYSTEM:
            return system()
