

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttitudeFrame(enum.StrEnum):
    """
    Accepted `vessel.attitude_frame` tokens (the vehicle reference frames).
    """

    ECL_BODY = "EclBody"
    ENU_BODY = "EnuBody"
    LVLH = "Lvlh"
    VLF_BODY = "VlfBody"
    BURN_BODY = "BurnBody"
    DOCK = "Dock"

    def visit(
        self,
        ecl_body: typing.Callable[[], T_Result],
        enu_body: typing.Callable[[], T_Result],
        lvlh: typing.Callable[[], T_Result],
        vlf_body: typing.Callable[[], T_Result],
        burn_body: typing.Callable[[], T_Result],
        dock: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AttitudeFrame.ECL_BODY:
            return ecl_body()
        if self is AttitudeFrame.ENU_BODY:
            return enu_body()
        if self is AttitudeFrame.LVLH:
            return lvlh()
        if self is AttitudeFrame.VLF_BODY:
            return vlf_body()
        if self is AttitudeFrame.BURN_BODY:
            return burn_body()
        if self is AttitudeFrame.DOCK:
            return dock()
