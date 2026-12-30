

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreLaneProtoConjoinedCategory(enum.StrEnum):
    """
    If the current lane is part of a merge/split area, indicates the type (split or merge) and whether the current lane is on the left or right or in the middle of the merge/split area, as seen in the direction of traffic. See go/lane-split-merge-schema
    """

    CONJOINED_NONE = "CONJOINED_NONE"
    CONJOINED_SPLIT_LEFT = "CONJOINED_SPLIT_LEFT"
    CONJOINED_SPLIT_MIDDLE = "CONJOINED_SPLIT_MIDDLE"
    CONJOINED_SPLIT_RIGHT = "CONJOINED_SPLIT_RIGHT"
    CONJOINED_MERGE_LEFT = "CONJOINED_MERGE_LEFT"
    CONJOINED_MERGE_MIDDLE = "CONJOINED_MERGE_MIDDLE"
    CONJOINED_MERGE_RIGHT = "CONJOINED_MERGE_RIGHT"

    def visit(
        self,
        conjoined_none: typing.Callable[[], T_Result],
        conjoined_split_left: typing.Callable[[], T_Result],
        conjoined_split_middle: typing.Callable[[], T_Result],
        conjoined_split_right: typing.Callable[[], T_Result],
        conjoined_merge_left: typing.Callable[[], T_Result],
        conjoined_merge_middle: typing.Callable[[], T_Result],
        conjoined_merge_right: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreLaneProtoConjoinedCategory.CONJOINED_NONE:
            return conjoined_none()
        if self is GeostoreLaneProtoConjoinedCategory.CONJOINED_SPLIT_LEFT:
            return conjoined_split_left()
        if self is GeostoreLaneProtoConjoinedCategory.CONJOINED_SPLIT_MIDDLE:
            return conjoined_split_middle()
        if self is GeostoreLaneProtoConjoinedCategory.CONJOINED_SPLIT_RIGHT:
            return conjoined_split_right()
        if self is GeostoreLaneProtoConjoinedCategory.CONJOINED_MERGE_LEFT:
            return conjoined_merge_left()
        if self is GeostoreLaneProtoConjoinedCategory.CONJOINED_MERGE_MIDDLE:
            return conjoined_merge_middle()
        if self is GeostoreLaneProtoConjoinedCategory.CONJOINED_MERGE_RIGHT:
            return conjoined_merge_right()
