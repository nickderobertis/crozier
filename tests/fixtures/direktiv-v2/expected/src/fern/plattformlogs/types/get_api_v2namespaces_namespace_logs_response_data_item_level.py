

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV2NamespacesNamespaceLogsResponseDataItemLevel(enum.StrEnum):
    INFO = "INFO"
    ERROR = "ERROR"
    WARNING = "WARNING"
    DEBUG = "DEBUG"

    def visit(
        self,
        info: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        warning: typing.Callable[[], T_Result],
        debug: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiV2NamespacesNamespaceLogsResponseDataItemLevel.INFO:
            return info()
        if self is GetApiV2NamespacesNamespaceLogsResponseDataItemLevel.ERROR:
            return error()
        if self is GetApiV2NamespacesNamespaceLogsResponseDataItemLevel.WARNING:
            return warning()
        if self is GetApiV2NamespacesNamespaceLogsResponseDataItemLevel.DEBUG:
            return debug()
