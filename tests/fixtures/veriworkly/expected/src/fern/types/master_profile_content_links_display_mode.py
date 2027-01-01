

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MasterProfileContentLinksDisplayMode(enum.StrEnum):
    ICON = "icon"
    URL = "url"
    ICON_USERNAME = "icon-username"

    def visit(
        self,
        icon: typing.Callable[[], T_Result],
        url: typing.Callable[[], T_Result],
        icon_username: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MasterProfileContentLinksDisplayMode.ICON:
            return icon()
        if self is MasterProfileContentLinksDisplayMode.URL:
            return url()
        if self is MasterProfileContentLinksDisplayMode.ICON_USERNAME:
            return icon_username()
