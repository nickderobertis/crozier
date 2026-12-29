

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DatasetAnalysisVersion(enum.StrEnum):
    DATASET_INSPECTION_V1 = "dataset-inspection-v1"

    def visit(self, dataset_inspection_v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is DatasetAnalysisVersion.DATASET_INSPECTION_V1:
            return dataset_inspection_v1()
