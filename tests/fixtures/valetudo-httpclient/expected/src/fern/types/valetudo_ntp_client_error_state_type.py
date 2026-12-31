

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ValetudoNtpClientErrorStateType(enum.StrEnum):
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
        if self is ValetudoNtpClientErrorStateType.UNKNOWN:
            return unknown()
        if self is ValetudoNtpClientErrorStateType.TRANSIENT:
            return transient()
        if self is ValetudoNtpClientErrorStateType.NAME_RESOLUTION:
            return name_resolution()
        if self is ValetudoNtpClientErrorStateType.CONNECTION:
            return connection()
        if self is ValetudoNtpClientErrorStateType.PERSISTING:
            return persisting()
