

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreOverrideBorderStatusProtoStatus(enum.StrEnum):
    """
    The override status, from the BorderStatus enumeration. The value here must be different from the main status (otherwise there's no point in providing the override).
    """

    STATUS_NORMAL = "STATUS_NORMAL"
    STATUS_DISPUTED = "STATUS_DISPUTED"
    STATUS_UNSURVEYED = "STATUS_UNSURVEYED"
    STATUS_INTERNATIONAL_WATER = "STATUS_INTERNATIONAL_WATER"
    STATUS_NEVER_DISPLAY = "STATUS_NEVER_DISPLAY"
    STATUS_TREATY = "STATUS_TREATY"
    STATUS_PROVISIONAL = "STATUS_PROVISIONAL"
    STATUS_NO_LABEL = "STATUS_NO_LABEL"

    def visit(
        self,
        status_normal: typing.Callable[[], T_Result],
        status_disputed: typing.Callable[[], T_Result],
        status_unsurveyed: typing.Callable[[], T_Result],
        status_international_water: typing.Callable[[], T_Result],
        status_never_display: typing.Callable[[], T_Result],
        status_treaty: typing.Callable[[], T_Result],
        status_provisional: typing.Callable[[], T_Result],
        status_no_label: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreOverrideBorderStatusProtoStatus.STATUS_NORMAL:
            return status_normal()
        if self is GeostoreOverrideBorderStatusProtoStatus.STATUS_DISPUTED:
            return status_disputed()
        if self is GeostoreOverrideBorderStatusProtoStatus.STATUS_UNSURVEYED:
            return status_unsurveyed()
        if self is GeostoreOverrideBorderStatusProtoStatus.STATUS_INTERNATIONAL_WATER:
            return status_international_water()
        if self is GeostoreOverrideBorderStatusProtoStatus.STATUS_NEVER_DISPLAY:
            return status_never_display()
        if self is GeostoreOverrideBorderStatusProtoStatus.STATUS_TREATY:
            return status_treaty()
        if self is GeostoreOverrideBorderStatusProtoStatus.STATUS_PROVISIONAL:
            return status_provisional()
        if self is GeostoreOverrideBorderStatusProtoStatus.STATUS_NO_LABEL:
            return status_no_label()
