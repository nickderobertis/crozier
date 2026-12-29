

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SweepDraftTasksItem(enum.StrEnum):
    ZERO_UPDATE = "zero_update"
    FEW_SHOT = "few_shot"
    FULL_RETRAIN = "full_retrain"

    def visit(
        self,
        zero_update: typing.Callable[[], T_Result],
        few_shot: typing.Callable[[], T_Result],
        full_retrain: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SweepDraftTasksItem.ZERO_UPDATE:
            return zero_update()
        if self is SweepDraftTasksItem.FEW_SHOT:
            return few_shot()
        if self is SweepDraftTasksItem.FULL_RETRAIN:
            return full_retrain()
