

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TbResourceIdEntityType(enum.StrEnum):
    """
    string
    """

    TB_RESOURCE = "TB_RESOURCE"

    def visit(self, tb_resource: typing.Callable[[], T_Result]) -> T_Result:
        if self is TbResourceIdEntityType.TB_RESOURCE:
            return tb_resource()
