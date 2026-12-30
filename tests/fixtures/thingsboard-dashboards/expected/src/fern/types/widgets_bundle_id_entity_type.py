

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WidgetsBundleIdEntityType(enum.StrEnum):
    """
    string
    """

    WIDGETS_BUNDLE = "WIDGETS_BUNDLE"

    def visit(self, widgets_bundle: typing.Callable[[], T_Result]) -> T_Result:
        if self is WidgetsBundleIdEntityType.WIDGETS_BUNDLE:
            return widgets_bundle()
