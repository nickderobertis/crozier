

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LinkWebhookEventEventTwo(enum.StrEnum):
    LINK_DELETED = "link.deleted"

    def visit(self, link_deleted: typing.Callable[[], T_Result]) -> T_Result:
        if self is LinkWebhookEventEventTwo.LINK_DELETED:
            return link_deleted()
