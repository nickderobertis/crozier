

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageSearchImageLicenseInfoCopyrightNoticeSourceType(enum.StrEnum):
    """
    Source type for copyright_notice field.
    """

    UNKNOWN_SOURCE = "UNKNOWN_SOURCE"
    SCHEMA_ORG_MARKUP = "SCHEMA_ORG_MARKUP"
    IPTC_METADATA = "IPTC_METADATA"

    def visit(
        self,
        unknown_source: typing.Callable[[], T_Result],
        schema_org_markup: typing.Callable[[], T_Result],
        iptc_metadata: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageSearchImageLicenseInfoCopyrightNoticeSourceType.UNKNOWN_SOURCE:
            return unknown_source()
        if self is ImageSearchImageLicenseInfoCopyrightNoticeSourceType.SCHEMA_ORG_MARKUP:
            return schema_org_markup()
        if self is ImageSearchImageLicenseInfoCopyrightNoticeSourceType.IPTC_METADATA:
            return iptc_metadata()
