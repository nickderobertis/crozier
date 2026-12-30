

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoodsVaryingItemTypeVatCode(enum.StrEnum):
    """
    VAT rate codes.
    """

    NO_NDS = "NO_NDS"
    NDS0 = "NDS_0"
    NDS10 = "NDS_10"
    NDS20 = "NDS_20"
    NDS10110 = "NDS_10_110"
    NDS20120 = "NDS_20_120"

    def visit(
        self,
        no_nds: typing.Callable[[], T_Result],
        nds0: typing.Callable[[], T_Result],
        nds10: typing.Callable[[], T_Result],
        nds20: typing.Callable[[], T_Result],
        nds10110: typing.Callable[[], T_Result],
        nds20120: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoodsVaryingItemTypeVatCode.NO_NDS:
            return no_nds()
        if self is GoodsVaryingItemTypeVatCode.NDS0:
            return nds0()
        if self is GoodsVaryingItemTypeVatCode.NDS10:
            return nds10()
        if self is GoodsVaryingItemTypeVatCode.NDS20:
            return nds20()
        if self is GoodsVaryingItemTypeVatCode.NDS10110:
            return nds10110()
        if self is GoodsVaryingItemTypeVatCode.NDS20120:
            return nds20120()
