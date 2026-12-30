

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreRouteAssociationProtoDisplayPreference(enum.StrEnum):
    """
    clang-format on
    """

    DISPLAY_PREFERRED = "DISPLAY_PREFERRED"
    DISPLAY_BEST = "DISPLAY_BEST"
    DISPLAY_OK = "DISPLAY_OK"
    DISPLAY_HIDE = "DISPLAY_HIDE"

    def visit(
        self,
        display_preferred: typing.Callable[[], T_Result],
        display_best: typing.Callable[[], T_Result],
        display_ok: typing.Callable[[], T_Result],
        display_hide: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreRouteAssociationProtoDisplayPreference.DISPLAY_PREFERRED:
            return display_preferred()
        if self is GeostoreRouteAssociationProtoDisplayPreference.DISPLAY_BEST:
            return display_best()
        if self is GeostoreRouteAssociationProtoDisplayPreference.DISPLAY_OK:
            return display_ok()
        if self is GeostoreRouteAssociationProtoDisplayPreference.DISPLAY_HIDE:
            return display_hide()
