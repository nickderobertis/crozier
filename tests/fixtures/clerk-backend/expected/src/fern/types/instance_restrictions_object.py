

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InstanceRestrictionsObject(enum.StrEnum):
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    INSTANCE_RESTRICTIONS = "instance_restrictions"

    def visit(self, instance_restrictions: typing.Callable[[], T_Result]) -> T_Result:
        if self is InstanceRestrictionsObject.INSTANCE_RESTRICTIONS:
            return instance_restrictions()
