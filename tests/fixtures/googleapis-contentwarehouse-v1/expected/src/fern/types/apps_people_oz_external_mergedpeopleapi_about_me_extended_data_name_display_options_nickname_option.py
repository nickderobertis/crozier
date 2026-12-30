

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataNameDisplayOptionsNicknameOption(enum.StrEnum):
    UNKNOWN_NICKNAME_OPTION = "UNKNOWN_NICKNAME_OPTION"
    QUOTED_NICKNAME = "QUOTED_NICKNAME"
    PAREN_NICKNAME = "PAREN_NICKNAME"

    def visit(
        self,
        unknown_nickname_option: typing.Callable[[], T_Result],
        quoted_nickname: typing.Callable[[], T_Result],
        paren_nickname: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataNameDisplayOptionsNicknameOption.UNKNOWN_NICKNAME_OPTION
        ):
            return unknown_nickname_option()
        if (
            self
            is AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataNameDisplayOptionsNicknameOption.QUOTED_NICKNAME
        ):
            return quoted_nickname()
        if (
            self
            is AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataNameDisplayOptionsNicknameOption.PAREN_NICKNAME
        ):
            return paren_nickname()
