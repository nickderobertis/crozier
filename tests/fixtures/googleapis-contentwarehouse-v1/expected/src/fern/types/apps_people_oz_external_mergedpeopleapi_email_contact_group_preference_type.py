

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiEmailContactGroupPreferenceType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    GMAIL = "GMAIL"

    def visit(self, unknown: typing.Callable[[], T_Result], gmail: typing.Callable[[], T_Result]) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiEmailContactGroupPreferenceType.UNKNOWN:
            return unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiEmailContactGroupPreferenceType.GMAIL:
            return gmail()
