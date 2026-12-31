

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostApiFeatureFlagsOverridesRequestValue(enum.StrEnum):
    ON = "on"
    OFF = "off"
    COLLAPSED = "collapsed"

    def visit(
        self,
        on: typing.Callable[[], T_Result],
        off: typing.Callable[[], T_Result],
        collapsed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostApiFeatureFlagsOverridesRequestValue.ON:
            return on()
        if self is PostApiFeatureFlagsOverridesRequestValue.OFF:
            return off()
        if self is PostApiFeatureFlagsOverridesRequestValue.COLLAPSED:
            return collapsed()
