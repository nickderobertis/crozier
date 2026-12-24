

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ModelSubType(enum.StrEnum):
    """
    The supported model subtypes.
    """

    AD = "Ad"
    MATERIAL_PACK = "MaterialPack"
    PACKAGE = "Package"

    def visit(
        self,
        ad: typing.Callable[[], T_Result],
        material_pack: typing.Callable[[], T_Result],
        package: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ModelSubType.AD:
            return ad()
        if self is ModelSubType.MATERIAL_PACK:
            return material_pack()
        if self is ModelSubType.PACKAGE:
            return package()
