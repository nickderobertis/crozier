

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class V3Environment(enum.StrEnum):
    HOSTED = "hosted"
    VPC = "vpc"

    def visit(self, hosted: typing.Callable[[], T_Result], vpc: typing.Callable[[], T_Result]) -> T_Result:
        if self is V3Environment.HOSTED:
            return hosted()
        if self is V3Environment.VPC:
            return vpc()
