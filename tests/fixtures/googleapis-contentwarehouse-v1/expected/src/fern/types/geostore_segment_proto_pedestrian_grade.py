

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreSegmentProtoPedestrianGrade(enum.StrEnum):
    PEDESTRIAN_GRADE_FLAT = "PEDESTRIAN_GRADE_FLAT"
    PEDESTRIAN_GRADE_UP = "PEDESTRIAN_GRADE_UP"
    PEDESTRIAN_GRADE_DOWN = "PEDESTRIAN_GRADE_DOWN"

    def visit(
        self,
        pedestrian_grade_flat: typing.Callable[[], T_Result],
        pedestrian_grade_up: typing.Callable[[], T_Result],
        pedestrian_grade_down: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreSegmentProtoPedestrianGrade.PEDESTRIAN_GRADE_FLAT:
            return pedestrian_grade_flat()
        if self is GeostoreSegmentProtoPedestrianGrade.PEDESTRIAN_GRADE_UP:
            return pedestrian_grade_up()
        if self is GeostoreSegmentProtoPedestrianGrade.PEDESTRIAN_GRADE_DOWN:
            return pedestrian_grade_down()
