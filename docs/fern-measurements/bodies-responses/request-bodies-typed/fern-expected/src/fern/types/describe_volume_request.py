

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DescribeVolumeRequest(enum.StrEnum):
    """
    How loud.
    """

    QUIET = "quiet"
    LOUD = "loud"

    def visit(self, quiet: typing.Callable[[], T_Result], loud: typing.Callable[[], T_Result]) -> T_Result:
        if self is DescribeVolumeRequest.QUIET:
            return quiet()
        if self is DescribeVolumeRequest.LOUD:
            return loud()
