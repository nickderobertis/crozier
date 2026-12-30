

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV2NtpclientStatusResponseStateTwoType(enum.StrEnum):
    UNKNOWN = "unknown"
    TRANSIENT = "transient"
    NAME_RESOLUTION = "name_resolution"
    CONNECTION = "connection"
    PERSISTING = "persisting"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        transient: typing.Callable[[], T_Result],
        name_resolution: typing.Callable[[], T_Result],
        connection: typing.Callable[[], T_Result],
        persisting: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiV2NtpclientStatusResponseStateTwoType.UNKNOWN:
            return unknown()
        if self is GetApiV2NtpclientStatusResponseStateTwoType.TRANSIENT:
            return transient()
        if self is GetApiV2NtpclientStatusResponseStateTwoType.NAME_RESOLUTION:
            return name_resolution()
        if self is GetApiV2NtpclientStatusResponseStateTwoType.CONNECTION:
            return connection()
        if self is GetApiV2NtpclientStatusResponseStateTwoType.PERSISTING:
            return persisting()
