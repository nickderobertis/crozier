

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SdpScript(enum.StrEnum):
    VIS_RECEIVE = "vis-receive"
    POINTING_OFFSET = "pointing-offset"
    CONTINUUM_IMAGING = "continuum-imaging"

    def visit(
        self,
        vis_receive: typing.Callable[[], T_Result],
        pointing_offset: typing.Callable[[], T_Result],
        continuum_imaging: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SdpScript.VIS_RECEIVE:
            return vis_receive()
        if self is SdpScript.POINTING_OFFSET:
            return pointing_offset()
        if self is SdpScript.CONTINUUM_IMAGING:
            return continuum_imaging()
