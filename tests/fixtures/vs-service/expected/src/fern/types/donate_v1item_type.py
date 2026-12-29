

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DonateV1ItemType(enum.StrEnum):
    ITEM_TYPE_UNSPECIFIED = "ITEM_TYPE_UNSPECIFIED"
    ITEM_TYPE_ITEM = "ITEM_TYPE_ITEM"
    ITEM_TYPE_KIT = "ITEM_TYPE_KIT"

    def visit(
        self,
        item_type_unspecified: typing.Callable[[], T_Result],
        item_type_item: typing.Callable[[], T_Result],
        item_type_kit: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DonateV1ItemType.ITEM_TYPE_UNSPECIFIED:
            return item_type_unspecified()
        if self is DonateV1ItemType.ITEM_TYPE_ITEM:
            return item_type_item()
        if self is DonateV1ItemType.ITEM_TYPE_KIT:
            return item_type_kit()
