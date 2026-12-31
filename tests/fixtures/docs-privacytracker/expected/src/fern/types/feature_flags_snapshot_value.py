

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FeatureFlagsSnapshotValue(enum.StrEnum):
    ON = "on"
    OFF = "off"
    COLLAPSED = "collapsed"

    def visit(
        self,
        on: typing.Callable[[], T_Result],
        off: typing.Callable[[], T_Result],
        collapsed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FeatureFlagsSnapshotValue.ON:
            return on()
        if self is FeatureFlagsSnapshotValue.OFF:
            return off()
        if self is FeatureFlagsSnapshotValue.COLLAPSED:
            return collapsed()
