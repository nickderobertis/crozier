

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DeleteImageRequestType(enum.StrEnum):
    TENANT = "tenant"
    SYSTEM = "system"

    def visit(self, tenant: typing.Callable[[], T_Result], system: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeleteImageRequestType.TENANT:
            return tenant()
        if self is DeleteImageRequestType.SYSTEM:
            return system()
