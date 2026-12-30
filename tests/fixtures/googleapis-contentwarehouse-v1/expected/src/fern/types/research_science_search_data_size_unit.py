

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResearchScienceSearchDataSizeUnit(enum.StrEnum):
    """
    The data size unit
    """

    UNIT_UNSPECIFIED = "UNIT_UNSPECIFIED"
    BYTE = "BYTE"
    KB = "KB"
    MB = "MB"
    GB = "GB"
    TB = "TB"
    PB = "PB"
    EB = "EB"
    KIB = "KIB"
    MIB = "MIB"
    GIB = "GIB"
    TIB = "TIB"
    PIB = "PIB"
    EIB = "EIB"

    def visit(
        self,
        unit_unspecified: typing.Callable[[], T_Result],
        byte: typing.Callable[[], T_Result],
        kb: typing.Callable[[], T_Result],
        mb: typing.Callable[[], T_Result],
        gb: typing.Callable[[], T_Result],
        tb: typing.Callable[[], T_Result],
        pb: typing.Callable[[], T_Result],
        eb: typing.Callable[[], T_Result],
        kib: typing.Callable[[], T_Result],
        mib: typing.Callable[[], T_Result],
        gib: typing.Callable[[], T_Result],
        tib: typing.Callable[[], T_Result],
        pib: typing.Callable[[], T_Result],
        eib: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResearchScienceSearchDataSizeUnit.UNIT_UNSPECIFIED:
            return unit_unspecified()
        if self is ResearchScienceSearchDataSizeUnit.BYTE:
            return byte()
        if self is ResearchScienceSearchDataSizeUnit.KB:
            return kb()
        if self is ResearchScienceSearchDataSizeUnit.MB:
            return mb()
        if self is ResearchScienceSearchDataSizeUnit.GB:
            return gb()
        if self is ResearchScienceSearchDataSizeUnit.TB:
            return tb()
        if self is ResearchScienceSearchDataSizeUnit.PB:
            return pb()
        if self is ResearchScienceSearchDataSizeUnit.EB:
            return eb()
        if self is ResearchScienceSearchDataSizeUnit.KIB:
            return kib()
        if self is ResearchScienceSearchDataSizeUnit.MIB:
            return mib()
        if self is ResearchScienceSearchDataSizeUnit.GIB:
            return gib()
        if self is ResearchScienceSearchDataSizeUnit.TIB:
            return tib()
        if self is ResearchScienceSearchDataSizeUnit.PIB:
            return pib()
        if self is ResearchScienceSearchDataSizeUnit.EIB:
            return eib()
