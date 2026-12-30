

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CatalogDatasetFormat(enum.StrEnum):
    OPENDPD_DATASET_V1 = "opendpd-dataset-v1"

    def visit(self, opendpd_dataset_v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is CatalogDatasetFormat.OPENDPD_DATASET_V1:
            return opendpd_dataset_v1()
