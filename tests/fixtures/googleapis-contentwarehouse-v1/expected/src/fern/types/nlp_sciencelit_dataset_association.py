

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSciencelitDatasetAssociation(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    DATABANK = "DATABANK"
    CITATION = "CITATION"
    MATCH = "MATCH"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        databank: typing.Callable[[], T_Result],
        citation: typing.Callable[[], T_Result],
        match: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSciencelitDatasetAssociation.UNKNOWN:
            return unknown()
        if self is NlpSciencelitDatasetAssociation.DATABANK:
            return databank()
        if self is NlpSciencelitDatasetAssociation.CITATION:
            return citation()
        if self is NlpSciencelitDatasetAssociation.MATCH:
            return match()
