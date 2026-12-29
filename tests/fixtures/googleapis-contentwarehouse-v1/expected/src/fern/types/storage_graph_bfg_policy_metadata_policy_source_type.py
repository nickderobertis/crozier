

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StorageGraphBfgPolicyMetadataPolicySourceType(enum.StrEnum):
    """
    Policy metadata are VERTICAL by default. Vertical policy makers / providers does not need to set this field explicitly.
    """

    UNKNOWN = "UNKNOWN"
    VERTICAL = "VERTICAL"
    HORIZONTAL = "HORIZONTAL"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        vertical: typing.Callable[[], T_Result],
        horizontal: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StorageGraphBfgPolicyMetadataPolicySourceType.UNKNOWN:
            return unknown()
        if self is StorageGraphBfgPolicyMetadataPolicySourceType.VERTICAL:
            return vertical()
        if self is StorageGraphBfgPolicyMetadataPolicySourceType.HORIZONTAL:
            return horizontal()
