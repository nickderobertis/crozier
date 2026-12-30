

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoFileFramePackingArrangementType(enum.StrEnum):
    """
    Arrangement type
    """

    FPA_NONE = "FPA_NONE"
    FPA_CHECKERBOARD = "FPA_CHECKERBOARD"
    FPA_COL_ALTERNATION = "FPA_COL_ALTERNATION"
    FPA_ROW_ALTERNATION = "FPA_ROW_ALTERNATION"
    FPA_SIDE_BY_SIDE = "FPA_SIDE_BY_SIDE"
    FPA_TOP_TO_BOTTOM = "FPA_TOP_TO_BOTTOM"
    FPA_FRAME_ALTERNATION = "FPA_FRAME_ALTERNATION"

    def visit(
        self,
        fpa_none: typing.Callable[[], T_Result],
        fpa_checkerboard: typing.Callable[[], T_Result],
        fpa_col_alternation: typing.Callable[[], T_Result],
        fpa_row_alternation: typing.Callable[[], T_Result],
        fpa_side_by_side: typing.Callable[[], T_Result],
        fpa_top_to_bottom: typing.Callable[[], T_Result],
        fpa_frame_alternation: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoFileFramePackingArrangementType.FPA_NONE:
            return fpa_none()
        if self is VideoFileFramePackingArrangementType.FPA_CHECKERBOARD:
            return fpa_checkerboard()
        if self is VideoFileFramePackingArrangementType.FPA_COL_ALTERNATION:
            return fpa_col_alternation()
        if self is VideoFileFramePackingArrangementType.FPA_ROW_ALTERNATION:
            return fpa_row_alternation()
        if self is VideoFileFramePackingArrangementType.FPA_SIDE_BY_SIDE:
            return fpa_side_by_side()
        if self is VideoFileFramePackingArrangementType.FPA_TOP_TO_BOTTOM:
            return fpa_top_to_bottom()
        if self is VideoFileFramePackingArrangementType.FPA_FRAME_ALTERNATION:
            return fpa_frame_alternation()
