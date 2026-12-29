

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ServerResponseMetaIoModelcontextprotocolRegistryOfficialStatus(enum.StrEnum):
    """
    Server lifecycle status
    """

    ACTIVE = "active"
    DEPRECATED = "deprecated"
    DELETED = "deleted"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        deprecated: typing.Callable[[], T_Result],
        deleted: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ServerResponseMetaIoModelcontextprotocolRegistryOfficialStatus.ACTIVE:
            return active()
        if self is ServerResponseMetaIoModelcontextprotocolRegistryOfficialStatus.DEPRECATED:
            return deprecated()
        if self is ServerResponseMetaIoModelcontextprotocolRegistryOfficialStatus.DELETED:
            return deleted()
