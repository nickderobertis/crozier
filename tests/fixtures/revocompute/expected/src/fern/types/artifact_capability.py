

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ArtifactCapability(enum.StrEnum):
    """
    Generic rendering capability. Consumers fall back to download for unknown and download_only.
    """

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
        if self is ArtifactCapability.MOLECULAR_STRUCTURE:
            return molecular_structure()
        if self is ArtifactCapability.TABLE:
            return table()
        if self is ArtifactCapability.PLOT:
            return plot()
        if self is ArtifactCapability.IMAGE:
            return image()
        if self is ArtifactCapability.TEXT:
            return text()
        if self is ArtifactCapability.ARCHIVE:
            return archive()
        if self is ArtifactCapability.DOWNLOAD_ONLY:
            return download_only()
        if self is ArtifactCapability.UNKNOWN:
            return unknown()
