

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkflowType(enum.StrEnum):
    """
    Workflow type
    """

    ASSET_V1 = "AssetV1"

    def visit(self, asset_v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is WorkflowType.ASSET_V1:
            return asset_v1()
