

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreComposableItemProtoPriceFormat(enum.StrEnum):
    """
    Represents which price format is being used by this item, which determines the usage/meaning of the “price” field above. Optional – the default value is legal and safe (represents no price if the “price” field is unset).
    """

    PRICE_FORMAT_DEFAULT = "PRICE_FORMAT_DEFAULT"
    PRICE_FORMAT_VARIES = "PRICE_FORMAT_VARIES"

    def visit(
        self, price_format_default: typing.Callable[[], T_Result], price_format_varies: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is GeostoreComposableItemProtoPriceFormat.PRICE_FORMAT_DEFAULT:
            return price_format_default()
        if self is GeostoreComposableItemProtoPriceFormat.PRICE_FORMAT_VARIES:
            return price_format_varies()
