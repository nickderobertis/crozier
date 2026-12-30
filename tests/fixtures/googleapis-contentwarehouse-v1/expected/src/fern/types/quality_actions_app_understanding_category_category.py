

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityActionsAppUnderstandingCategoryCategory(enum.StrEnum):
    MUSIC = "MUSIC"
    GAME = "GAME"
    NEWS = "NEWS"
    VIDEO = "VIDEO"
    CHAT = "CHAT"

    def visit(
        self,
        music: typing.Callable[[], T_Result],
        game: typing.Callable[[], T_Result],
        news: typing.Callable[[], T_Result],
        video: typing.Callable[[], T_Result],
        chat: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityActionsAppUnderstandingCategoryCategory.MUSIC:
            return music()
        if self is QualityActionsAppUnderstandingCategoryCategory.GAME:
            return game()
        if self is QualityActionsAppUnderstandingCategoryCategory.NEWS:
            return news()
        if self is QualityActionsAppUnderstandingCategoryCategory.VIDEO:
            return video()
        if self is QualityActionsAppUnderstandingCategoryCategory.CHAT:
            return chat()
