

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingDupsComputedLocalizedAlternateNamesLocaleEntryDeviceMatchInfo(enum.StrEnum):
    """
    Device match info calculated only by URL pattern.
    """

    UNKNOWN = "UNKNOWN"
    WWW_TO_WWW = "WWW_TO_WWW"
    WWW_TO_M = "WWW_TO_M"
    M_TO_M = "M_TO_M"
    M_TO_WWW = "M_TO_WWW"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        www_to_www: typing.Callable[[], T_Result],
        www_to_m: typing.Callable[[], T_Result],
        m_to_m: typing.Callable[[], T_Result],
        m_to_www: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingDupsComputedLocalizedAlternateNamesLocaleEntryDeviceMatchInfo.UNKNOWN:
            return unknown()
        if self is IndexingDupsComputedLocalizedAlternateNamesLocaleEntryDeviceMatchInfo.WWW_TO_WWW:
            return www_to_www()
        if self is IndexingDupsComputedLocalizedAlternateNamesLocaleEntryDeviceMatchInfo.WWW_TO_M:
            return www_to_m()
        if self is IndexingDupsComputedLocalizedAlternateNamesLocaleEntryDeviceMatchInfo.M_TO_M:
            return m_to_m()
        if self is IndexingDupsComputedLocalizedAlternateNamesLocaleEntryDeviceMatchInfo.M_TO_WWW:
            return m_to_www()
