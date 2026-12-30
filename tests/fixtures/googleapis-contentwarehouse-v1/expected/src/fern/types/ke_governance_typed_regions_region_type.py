

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KeGovernanceTypedRegionsRegionType(enum.StrEnum):
    """
    The particular type of region should be explicitly set to disambiguate.
    """

    UNKNOWN = "UNKNOWN"
    FRONTEND_REGION_CODE = "FRONTEND_REGION_CODE"
    TRUSTED_LOCATION_VIEW_REGION_CODE = "TRUSTED_LOCATION_VIEW_REGION_CODE"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        frontend_region_code: typing.Callable[[], T_Result],
        trusted_location_view_region_code: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KeGovernanceTypedRegionsRegionType.UNKNOWN:
            return unknown()
        if self is KeGovernanceTypedRegionsRegionType.FRONTEND_REGION_CODE:
            return frontend_region_code()
        if self is KeGovernanceTypedRegionsRegionType.TRUSTED_LOCATION_VIEW_REGION_CODE:
            return trusted_location_view_region_code()
