

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogicalResultFileCapability(enum.StrEnum):
    MOLECULAR_STRUCTURE = "molecular_structure"
    TABLE = "table"
    PLOT = "plot"
    IMAGE = "image"
    TEXT = "text"
    ARCHIVE = "archive"
    DOWNLOAD_ONLY = "download_only"
    UNKNOWN = "unknown"

    def visit(
        self,
        molecular_structure: typing.Callable[[], T_Result],
        table: typing.Callable[[], T_Result],
        plot: typing.Callable[[], T_Result],
        image: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
        archive: typing.Callable[[], T_Result],
        download_only: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LogicalResultFileCapability.MOLECULAR_STRUCTURE:
            return molecular_structure()
        if self is LogicalResultFileCapability.TABLE:
            return table()
        if self is LogicalResultFileCapability.PLOT:
            return plot()
        if self is LogicalResultFileCapability.IMAGE:
            return image()
        if self is LogicalResultFileCapability.TEXT:
            return text()
        if self is LogicalResultFileCapability.ARCHIVE:
            return archive()
        if self is LogicalResultFileCapability.DOWNLOAD_ONLY:
            return download_only()
        if self is LogicalResultFileCapability.UNKNOWN:
            return unknown()
