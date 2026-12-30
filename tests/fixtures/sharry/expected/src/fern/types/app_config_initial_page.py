

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppConfigInitialPage(enum.StrEnum):
    """
    The inital page to show after logging in.
    """

    HOME = "home"
    UPLOADS = "uploads"
    SHARE = "share"

    def visit(
        self,
        home: typing.Callable[[], T_Result],
        uploads: typing.Callable[[], T_Result],
        share: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppConfigInitialPage.HOME:
            return home()
        if self is AppConfigInitialPage.UPLOADS:
            return uploads()
        if self is AppConfigInitialPage.SHARE:
            return share()
