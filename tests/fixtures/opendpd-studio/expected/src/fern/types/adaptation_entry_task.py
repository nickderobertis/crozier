

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AdaptationEntryTask(enum.StrEnum):
    TRAIN_PA = "train_pa"
    TRAIN_DPD = "train_dpd"

    def visit(self, train_pa: typing.Callable[[], T_Result], train_dpd: typing.Callable[[], T_Result]) -> T_Result:
        if self is AdaptationEntryTask.TRAIN_PA:
            return train_pa()
        if self is AdaptationEntryTask.TRAIN_DPD:
            return train_dpd()
