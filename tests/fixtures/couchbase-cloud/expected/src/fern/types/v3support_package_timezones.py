

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class V3SupportPackageTimezones(enum.StrEnum):
    """
    * `ET` - Eastern Time
    * `GMT` - Greenwich Mean Time
    * `IST` - India Standard Time
    * `PT` - Pacific Time
    """

    ET = "ET"
    GMT = "GMT"
    IST = "IST"
    PT = "PT"

    def visit(
        self,
        et: typing.Callable[[], T_Result],
        gmt: typing.Callable[[], T_Result],
        ist: typing.Callable[[], T_Result],
        pt: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is V3SupportPackageTimezones.ET:
            return et()
        if self is V3SupportPackageTimezones.GMT:
            return gmt()
        if self is V3SupportPackageTimezones.IST:
            return ist()
        if self is V3SupportPackageTimezones.PT:
            return pt()
