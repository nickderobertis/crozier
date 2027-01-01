

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MotdBannerSettingsMotdAndBannerSeverity(enum.StrEnum):
    WARNING = "warning"
    QUESTION = "question"
    ERROR = "error"
    INFO = "info"

    def visit(
        self,
        warning: typing.Callable[[], T_Result],
        question: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        info: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MotdBannerSettingsMotdAndBannerSeverity.WARNING:
            return warning()
        if self is MotdBannerSettingsMotdAndBannerSeverity.QUESTION:
            return question()
        if self is MotdBannerSettingsMotdAndBannerSeverity.ERROR:
            return error()
        if self is MotdBannerSettingsMotdAndBannerSeverity.INFO:
            return info()
