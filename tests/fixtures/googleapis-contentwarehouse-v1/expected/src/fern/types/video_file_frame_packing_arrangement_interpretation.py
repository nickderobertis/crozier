

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoFileFramePackingArrangementInterpretation(enum.StrEnum):
    """
    Content interpretation
    """

    FPA_INTERPRET_UNKNOWN = "FPA_INTERPRET_UNKNOWN"
    FPA_INTERPRET_LEFT_FIRST = "FPA_INTERPRET_LEFT_FIRST"
    FPA_INTERPRET_RIGHT_FIRST = "FPA_INTERPRET_RIGHT_FIRST"

    def visit(
        self,
        fpa_interpret_unknown: typing.Callable[[], T_Result],
        fpa_interpret_left_first: typing.Callable[[], T_Result],
        fpa_interpret_right_first: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoFileFramePackingArrangementInterpretation.FPA_INTERPRET_UNKNOWN:
            return fpa_interpret_unknown()
        if self is VideoFileFramePackingArrangementInterpretation.FPA_INTERPRET_LEFT_FIRST:
            return fpa_interpret_left_first()
        if self is VideoFileFramePackingArrangementInterpretation.FPA_INTERPRET_RIGHT_FIRST:
            return fpa_interpret_right_first()
