

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageSearchImageLicenseInfoLicenseType(enum.StrEnum):
    NO_LICENSE = "NO_LICENSE"
    CREATIVE_COMMONS_LICENSE = "CREATIVE_COMMONS_LICENSE"
    NON_CREATIVE_COMMONS_LICENSE = "NON_CREATIVE_COMMONS_LICENSE"

    def visit(
        self,
        no_license: typing.Callable[[], T_Result],
        creative_commons_license: typing.Callable[[], T_Result],
        non_creative_commons_license: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageSearchImageLicenseInfoLicenseType.NO_LICENSE:
            return no_license()
        if self is ImageSearchImageLicenseInfoLicenseType.CREATIVE_COMMONS_LICENSE:
            return creative_commons_license()
        if self is ImageSearchImageLicenseInfoLicenseType.NON_CREATIVE_COMMONS_LICENSE:
            return non_creative_commons_license()
