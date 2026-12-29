

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventSessionRetryAttemptPropertiesKind(enum.StrEnum):
    NETWORK = "network"
    RATE_LIMIT = "rate_limit"
    SERVER = "server"
    STREAM = "stream"
    UNKNOWN = "unknown"
    TERMINAL = "terminal"

    def visit(
        self,
        network: typing.Callable[[], T_Result],
        rate_limit: typing.Callable[[], T_Result],
        server: typing.Callable[[], T_Result],
        stream: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
        terminal: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventSessionRetryAttemptPropertiesKind.NETWORK:
            return network()
        if self is EventSessionRetryAttemptPropertiesKind.RATE_LIMIT:
            return rate_limit()
        if self is EventSessionRetryAttemptPropertiesKind.SERVER:
            return server()
        if self is EventSessionRetryAttemptPropertiesKind.STREAM:
            return stream()
        if self is EventSessionRetryAttemptPropertiesKind.UNKNOWN:
            return unknown()
        if self is EventSessionRetryAttemptPropertiesKind.TERMINAL:
            return terminal()
