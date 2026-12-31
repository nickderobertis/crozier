

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PreviewSettingsVisibility(enum.StrEnum):
    """
    Who opens the app's previews. `private`, the default: the people who may open the app when it is private, each after signing in, whatever the app's visibility is. `inherit`: the previews have the app's visibility.
    """

    INHERIT = "inherit"
    PRIVATE = "private"

    def visit(self, inherit: typing.Callable[[], T_Result], private: typing.Callable[[], T_Result]) -> T_Result:
        if self is PreviewSettingsVisibility.INHERIT:
            return inherit()
        if self is PreviewSettingsVisibility.PRIVATE:
            return private()
