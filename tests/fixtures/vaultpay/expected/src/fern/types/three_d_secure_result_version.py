

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ThreeDSecureResultVersion(enum.StrEnum):
    ONE0 = "1.0"
    TWO1 = "2.1"
    TWO2 = "2.2"

    def visit(
        self,
        one0: typing.Callable[[], T_Result],
        two1: typing.Callable[[], T_Result],
        two2: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ThreeDSecureResultVersion.ONE0:
            return one0()
        if self is ThreeDSecureResultVersion.TWO1:
            return two1()
        if self is ThreeDSecureResultVersion.TWO2:
            return two2()
