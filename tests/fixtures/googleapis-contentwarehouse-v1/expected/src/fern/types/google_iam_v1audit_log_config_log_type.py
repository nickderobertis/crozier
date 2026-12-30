

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleIamV1AuditLogConfigLogType(enum.StrEnum):
    """
    The log type that this config enables.
    """

    LOG_TYPE_UNSPECIFIED = "LOG_TYPE_UNSPECIFIED"
    ADMIN_READ = "ADMIN_READ"
    DATA_WRITE = "DATA_WRITE"
    DATA_READ = "DATA_READ"

    def visit(
        self,
        log_type_unspecified: typing.Callable[[], T_Result],
        admin_read: typing.Callable[[], T_Result],
        data_write: typing.Callable[[], T_Result],
        data_read: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleIamV1AuditLogConfigLogType.LOG_TYPE_UNSPECIFIED:
            return log_type_unspecified()
        if self is GoogleIamV1AuditLogConfigLogType.ADMIN_READ:
            return admin_read()
        if self is GoogleIamV1AuditLogConfigLogType.DATA_WRITE:
            return data_write()
        if self is GoogleIamV1AuditLogConfigLogType.DATA_READ:
            return data_read()
