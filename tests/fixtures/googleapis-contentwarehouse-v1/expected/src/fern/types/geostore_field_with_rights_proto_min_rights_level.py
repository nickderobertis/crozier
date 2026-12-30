

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreFieldWithRightsProtoMinRightsLevel(enum.StrEnum):
    """
    The minimum rights level among all current values for this feature property id.
    """

    UNKNOWN_RIGHTS = "UNKNOWN_RIGHTS"
    GT_RIGHTS = "GT_RIGHTS"
    FULL_RIGHTS = "FULL_RIGHTS"

    def visit(
        self,
        unknown_rights: typing.Callable[[], T_Result],
        gt_rights: typing.Callable[[], T_Result],
        full_rights: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreFieldWithRightsProtoMinRightsLevel.UNKNOWN_RIGHTS:
            return unknown_rights()
        if self is GeostoreFieldWithRightsProtoMinRightsLevel.GT_RIGHTS:
            return gt_rights()
        if self is GeostoreFieldWithRightsProtoMinRightsLevel.FULL_RIGHTS:
            return full_rights()
