

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantContextProviderVariantEmptyMidVariant(enum.StrEnum):
    UNSPECIFIED_EMPTY_MID_VARIANT = "UNSPECIFIED_EMPTY_MID_VARIANT"
    BACKDROP_CAST = "BACKDROP_CAST"
    CAST_RECEIVER = "CAST_RECEIVER"

    def visit(
        self,
        unspecified_empty_mid_variant: typing.Callable[[], T_Result],
        backdrop_cast: typing.Callable[[], T_Result],
        cast_receiver: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantContextProviderVariantEmptyMidVariant.UNSPECIFIED_EMPTY_MID_VARIANT:
            return unspecified_empty_mid_variant()
        if self is AssistantContextProviderVariantEmptyMidVariant.BACKDROP_CAST:
            return backdrop_cast()
        if self is AssistantContextProviderVariantEmptyMidVariant.CAST_RECEIVER:
            return cast_receiver()
