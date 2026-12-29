

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DatasetEvidenceSplit(enum.StrEnum):
    TRAIN = "train"
    VAL = "val"
    TEST = "test"

    def visit(
        self,
        train: typing.Callable[[], T_Result],
        val: typing.Callable[[], T_Result],
        test: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DatasetEvidenceSplit.TRAIN:
            return train()
        if self is DatasetEvidenceSplit.VAL:
            return val()
        if self is DatasetEvidenceSplit.TEST:
            return test()
