

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResearchScienceSearchReconciledMetadataMetadataType(enum.StrEnum):
    UNKNOWN_DATASET_TYPE = "UNKNOWN_DATASET_TYPE"
    DATASET_TYPE = "DATASET_TYPE"
    TABLE_TYPE = "TABLE_TYPE"
    FIGURE_TYPE = "FIGURE_TYPE"

    def visit(
        self,
        unknown_dataset_type: typing.Callable[[], T_Result],
        dataset_type: typing.Callable[[], T_Result],
        table_type: typing.Callable[[], T_Result],
        figure_type: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResearchScienceSearchReconciledMetadataMetadataType.UNKNOWN_DATASET_TYPE:
            return unknown_dataset_type()
        if self is ResearchScienceSearchReconciledMetadataMetadataType.DATASET_TYPE:
            return dataset_type()
        if self is ResearchScienceSearchReconciledMetadataMetadataType.TABLE_TYPE:
            return table_type()
        if self is ResearchScienceSearchReconciledMetadataMetadataType.FIGURE_TYPE:
            return figure_type()
