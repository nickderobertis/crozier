

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DownloadResourceIfChangedRequestScope(enum.StrEnum):
    SYSTEM = "system"
    TENANT = "tenant"

    def visit(self, system: typing.Callable[[], T_Result], tenant: typing.Callable[[], T_Result]) -> T_Result:
        if self is DownloadResourceIfChangedRequestScope.SYSTEM:
            return system()
        if self is DownloadResourceIfChangedRequestScope.TENANT:
            return tenant()
