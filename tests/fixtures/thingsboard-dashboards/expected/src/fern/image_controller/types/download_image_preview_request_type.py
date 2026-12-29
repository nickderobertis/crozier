

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DownloadImagePreviewRequestType(enum.StrEnum):
    TENANT = "tenant"
    SYSTEM = "system"

    def visit(self, tenant: typing.Callable[[], T_Result], system: typing.Callable[[], T_Result]) -> T_Result:
        if self is DownloadImagePreviewRequestType.TENANT:
            return tenant()
        if self is DownloadImagePreviewRequestType.SYSTEM:
            return system()
