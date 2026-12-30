

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ProbeNativeAudioResponseProduct(enum.StrEnum):
    MMO_COMPANION = "MMOCompanion"

    def visit(self, mmo_companion: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProbeNativeAudioResponseProduct.MMO_COMPANION:
            return mmo_companion()
