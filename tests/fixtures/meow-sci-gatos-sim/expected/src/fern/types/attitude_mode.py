

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttitudeMode(enum.StrEnum):
    """
    Accepted `vessel.attitude_mode` tokens. `manual` drops to manual; any other names a track target.
    """

    MANUAL = "manual"
    PROGRADE = "Prograde"
    RETROGRADE = "Retrograde"
    NORMAL = "Normal"
    ANTI_NORMAL = "AntiNormal"
    RADIAL_OUT = "RadialOut"
    RADIAL_IN = "RadialIn"
    TOWARD = "Toward"
    AWAY = "Away"
    ANTIVEL = "Antivel"
    ALIGN = "Align"
    FORWARD = "Forward"
    BACKWARD = "Backward"
    UP = "Up"
    DOWN = "Down"
    AHEAD = "Ahead"
    BEHIND = "Behind"
    OUTWARD = "Outward"
    INWARD = "Inward"
    POSITIVE_DV = "PositiveDv"
    NEGATIVE_DV = "NegativeDv"
    CUSTOM = "Custom"
    NONE = "None"

    def visit(
        self,
        manual: typing.Callable[[], T_Result],
        prograde: typing.Callable[[], T_Result],
        retrograde: typing.Callable[[], T_Result],
        normal: typing.Callable[[], T_Result],
        anti_normal: typing.Callable[[], T_Result],
        radial_out: typing.Callable[[], T_Result],
        radial_in: typing.Callable[[], T_Result],
        toward: typing.Callable[[], T_Result],
        away: typing.Callable[[], T_Result],
        antivel: typing.Callable[[], T_Result],
        align: typing.Callable[[], T_Result],
        forward: typing.Callable[[], T_Result],
        backward: typing.Callable[[], T_Result],
        up: typing.Callable[[], T_Result],
        down: typing.Callable[[], T_Result],
        ahead: typing.Callable[[], T_Result],
        behind: typing.Callable[[], T_Result],
        outward: typing.Callable[[], T_Result],
        inward: typing.Callable[[], T_Result],
        positive_dv: typing.Callable[[], T_Result],
        negative_dv: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AttitudeMode.MANUAL:
            return manual()
        if self is AttitudeMode.PROGRADE:
            return prograde()
        if self is AttitudeMode.RETROGRADE:
            return retrograde()
        if self is AttitudeMode.NORMAL:
            return normal()
        if self is AttitudeMode.ANTI_NORMAL:
            return anti_normal()
        if self is AttitudeMode.RADIAL_OUT:
            return radial_out()
        if self is AttitudeMode.RADIAL_IN:
            return radial_in()
        if self is AttitudeMode.TOWARD:
            return toward()
        if self is AttitudeMode.AWAY:
            return away()
        if self is AttitudeMode.ANTIVEL:
            return antivel()
        if self is AttitudeMode.ALIGN:
            return align()
        if self is AttitudeMode.FORWARD:
            return forward()
        if self is AttitudeMode.BACKWARD:
            return backward()
        if self is AttitudeMode.UP:
            return up()
        if self is AttitudeMode.DOWN:
            return down()
        if self is AttitudeMode.AHEAD:
            return ahead()
        if self is AttitudeMode.BEHIND:
            return behind()
        if self is AttitudeMode.OUTWARD:
            return outward()
        if self is AttitudeMode.INWARD:
            return inward()
        if self is AttitudeMode.POSITIVE_DV:
            return positive_dv()
        if self is AttitudeMode.NEGATIVE_DV:
            return negative_dv()
        if self is AttitudeMode.CUSTOM:
            return custom()
        if self is AttitudeMode.NONE:
            return none()
