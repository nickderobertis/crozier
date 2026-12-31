

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SupportTimezones(enum.StrEnum):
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
        if self is SupportTimezones.ET:
            return et()
        if self is SupportTimezones.GMT:
            return gmt()
        if self is SupportTimezones.IST:
            return ist()
        if self is SupportTimezones.PT:
            return pt()
