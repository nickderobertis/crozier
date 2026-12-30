

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ItemItemType(enum.StrEnum):
    """
    The type for this item.
    """

    UNSPECIFIED = "UNSPECIFIED"
    CONTENT_ITEM = "CONTENT_ITEM"
    CONTAINER_ITEM = "CONTAINER_ITEM"
    VIRTUAL_CONTAINER_ITEM = "VIRTUAL_CONTAINER_ITEM"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        content_item: typing.Callable[[], T_Result],
        container_item: typing.Callable[[], T_Result],
        virtual_container_item: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ItemItemType.UNSPECIFIED:
            return unspecified()
        if self is ItemItemType.CONTENT_ITEM:
            return content_item()
        if self is ItemItemType.CONTAINER_ITEM:
            return container_item()
        if self is ItemItemType.VIRTUAL_CONTAINER_ITEM:
            return virtual_container_item()
