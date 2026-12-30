

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CountryCountryAttachmentDocumentLocationSource(enum.StrEnum):
    """
    Specifies the origin of `geo_locations`. Right now, it can either come from deprecated Docloc system or the new Brainloc system when Docloc doesn't have sufficient evidence.
    """

    UNSPECIFIED = "UNSPECIFIED"
    DOCLOC = "DOCLOC"
    BRAINLOC = "BRAINLOC"
    LOGLOC = "LOGLOC"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        docloc: typing.Callable[[], T_Result],
        brainloc: typing.Callable[[], T_Result],
        logloc: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CountryCountryAttachmentDocumentLocationSource.UNSPECIFIED:
            return unspecified()
        if self is CountryCountryAttachmentDocumentLocationSource.DOCLOC:
            return docloc()
        if self is CountryCountryAttachmentDocumentLocationSource.BRAINLOC:
            return brainloc()
        if self is CountryCountryAttachmentDocumentLocationSource.LOGLOC:
            return logloc()
