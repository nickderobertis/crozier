

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MultiscaleFieldPresenceWellDefined(enum.StrEnum):
    WD_UNDEFINED = "WD_UNDEFINED"
    WD_WELL_DEFINED = "WD_WELL_DEFINED"
    WD_PARTIAL = "WD_PARTIAL"

    def visit(
        self,
        wd_undefined: typing.Callable[[], T_Result],
        wd_well_defined: typing.Callable[[], T_Result],
        wd_partial: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MultiscaleFieldPresenceWellDefined.WD_UNDEFINED:
            return wd_undefined()
        if self is MultiscaleFieldPresenceWellDefined.WD_WELL_DEFINED:
            return wd_well_defined()
        if self is MultiscaleFieldPresenceWellDefined.WD_PARTIAL:
            return wd_partial()
