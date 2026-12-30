

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityTimebasedLastSignificantUpdateAdjustmentsAdjustmentSource(enum.StrEnum):
    """
    If the selected LSU has been adjusted, i.e. the maximum passage timestamp, firstseen or contentage were assigned to LSU, the adjustment source is stored here.
    """

    UNSET = "UNSET"
    PASSAGE_TIMESTAMP = "PASSAGE_TIMESTAMP"
    FIRSTSEEN = "FIRSTSEEN"
    CONTENT_AGE = "CONTENT_AGE"

    def visit(
        self,
        unset: typing.Callable[[], T_Result],
        passage_timestamp: typing.Callable[[], T_Result],
        firstseen: typing.Callable[[], T_Result],
        content_age: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityTimebasedLastSignificantUpdateAdjustmentsAdjustmentSource.UNSET:
            return unset()
        if self is QualityTimebasedLastSignificantUpdateAdjustmentsAdjustmentSource.PASSAGE_TIMESTAMP:
            return passage_timestamp()
        if self is QualityTimebasedLastSignificantUpdateAdjustmentsAdjustmentSource.FIRSTSEEN:
            return firstseen()
        if self is QualityTimebasedLastSignificantUpdateAdjustmentsAdjustmentSource.CONTENT_AGE:
            return content_age()
