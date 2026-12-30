

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleAssistantAccessoryV1ScreenOutConfigDimensionsScreenShape(enum.StrEnum):
    """
    The shape of the device's screen
    """

    SCREEN_SHAPE_UNSPECIFIED = "SCREEN_SHAPE_UNSPECIFIED"
    SCREEN_SHAPE_OVAL = "SCREEN_SHAPE_OVAL"
    SCREEN_SHAPE_RECT = "SCREEN_SHAPE_RECT"

    def visit(
        self,
        screen_shape_unspecified: typing.Callable[[], T_Result],
        screen_shape_oval: typing.Callable[[], T_Result],
        screen_shape_rect: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleAssistantAccessoryV1ScreenOutConfigDimensionsScreenShape.SCREEN_SHAPE_UNSPECIFIED:
            return screen_shape_unspecified()
        if self is GoogleAssistantAccessoryV1ScreenOutConfigDimensionsScreenShape.SCREEN_SHAPE_OVAL:
            return screen_shape_oval()
        if self is GoogleAssistantAccessoryV1ScreenOutConfigDimensionsScreenShape.SCREEN_SHAPE_RECT:
            return screen_shape_rect()
