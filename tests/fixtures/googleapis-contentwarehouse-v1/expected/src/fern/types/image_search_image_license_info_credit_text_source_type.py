

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageSearchImageLicenseInfoCreditTextSourceType(enum.StrEnum):
    """
    Source type for credit_text field.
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
        if self is ImageSearchImageLicenseInfoCreditTextSourceType.UNKNOWN_SOURCE:
            return unknown_source()
        if self is ImageSearchImageLicenseInfoCreditTextSourceType.SCHEMA_ORG_MARKUP:
            return schema_org_markup()
        if self is ImageSearchImageLicenseInfoCreditTextSourceType.IPTC_METADATA:
            return iptc_metadata()
