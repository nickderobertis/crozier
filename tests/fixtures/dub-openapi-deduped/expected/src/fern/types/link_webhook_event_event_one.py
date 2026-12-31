

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LinkWebhookEventEventOne(enum.StrEnum):
    LINK_UPDATED = "link.updated"

    def visit(self, link_updated: typing.Callable[[], T_Result]) -> T_Result:
        if self is LinkWebhookEventEventOne.LINK_UPDATED:
            return link_updated()
