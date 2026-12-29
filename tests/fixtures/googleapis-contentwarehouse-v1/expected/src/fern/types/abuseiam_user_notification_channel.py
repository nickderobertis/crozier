

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AbuseiamUserNotificationChannel(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    BUILT_IN = "BUILT_IN"
    EMAIL = "EMAIL"
    GAIA = "GAIA"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        built_in: typing.Callable[[], T_Result],
        email: typing.Callable[[], T_Result],
        gaia: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AbuseiamUserNotificationChannel.UNKNOWN:
            return unknown()
        if self is AbuseiamUserNotificationChannel.BUILT_IN:
            return built_in()
        if self is AbuseiamUserNotificationChannel.EMAIL:
            return email()
        if self is AbuseiamUserNotificationChannel.GAIA:
            return gaia()
