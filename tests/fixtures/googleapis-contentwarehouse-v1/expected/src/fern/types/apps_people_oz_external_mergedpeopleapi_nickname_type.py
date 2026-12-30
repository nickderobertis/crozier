

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiNicknameType(enum.StrEnum):
    NICKNAME_UNKNOWN = "NICKNAME_UNKNOWN"
    DEFAULT = "DEFAULT"
    OTHER_NAME = "OTHER_NAME"
    MAIDEN_NAME = "MAIDEN_NAME"
    SHORT_NAME = "SHORT_NAME"
    INITIALS = "INITIALS"
    ALTERNATE_NAME = "ALTERNATE_NAME"

    def visit(
        self,
        nickname_unknown: typing.Callable[[], T_Result],
        default: typing.Callable[[], T_Result],
        other_name: typing.Callable[[], T_Result],
        maiden_name: typing.Callable[[], T_Result],
        short_name: typing.Callable[[], T_Result],
        initials: typing.Callable[[], T_Result],
        alternate_name: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiNicknameType.NICKNAME_UNKNOWN:
            return nickname_unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiNicknameType.DEFAULT:
            return default()
        if self is AppsPeopleOzExternalMergedpeopleapiNicknameType.OTHER_NAME:
            return other_name()
        if self is AppsPeopleOzExternalMergedpeopleapiNicknameType.MAIDEN_NAME:
            return maiden_name()
        if self is AppsPeopleOzExternalMergedpeopleapiNicknameType.SHORT_NAME:
            return short_name()
        if self is AppsPeopleOzExternalMergedpeopleapiNicknameType.INITIALS:
            return initials()
        if self is AppsPeopleOzExternalMergedpeopleapiNicknameType.ALTERNATE_NAME:
            return alternate_name()
