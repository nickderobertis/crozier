

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssetSubType(enum.StrEnum):
    INVALID = "Invalid"
    AD = "Ad"
    MATERIAL_PACK = "MaterialPack"
    PACKAGE = "Package"

    def visit(
        self,
        invalid: typing.Callable[[], T_Result],
        ad: typing.Callable[[], T_Result],
        material_pack: typing.Callable[[], T_Result],
        package: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssetSubType.INVALID:
            return invalid()
        if self is AssetSubType.AD:
            return ad()
        if self is AssetSubType.MATERIAL_PACK:
            return material_pack()
        if self is AssetSubType.PACKAGE:
            return package()
