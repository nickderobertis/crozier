

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TaskType(enum.StrEnum):
    TRAIN_PA = "train_pa"
    TRAIN_DPD = "train_dpd"
    RUN_DPD = "run_dpd"
    EVALUATE_MEASURED = "evaluate_measured"
    EVALUATE_PA = "evaluate_pa"

    def visit(
        self,
        train_pa: typing.Callable[[], T_Result],
        train_dpd: typing.Callable[[], T_Result],
        run_dpd: typing.Callable[[], T_Result],
        evaluate_measured: typing.Callable[[], T_Result],
        evaluate_pa: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TaskType.TRAIN_PA:
            return train_pa()
        if self is TaskType.TRAIN_DPD:
            return train_dpd()
        if self is TaskType.RUN_DPD:
            return run_dpd()
        if self is TaskType.EVALUATE_MEASURED:
            return evaluate_measured()
        if self is TaskType.EVALUATE_PA:
            return evaluate_pa()
