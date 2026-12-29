

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InstanceGroupPlacement(enum.StrEnum):
    """
    An enumeration.
    """

    ANY = "any"
    CLUSTER = "cluster"

    def visit(self, any: typing.Callable[[], T_Result], cluster: typing.Callable[[], T_Result]) -> T_Result:
        if self is InstanceGroupPlacement.ANY:
            return any()
        if self is InstanceGroupPlacement.CLUSTER:
            return cluster()
