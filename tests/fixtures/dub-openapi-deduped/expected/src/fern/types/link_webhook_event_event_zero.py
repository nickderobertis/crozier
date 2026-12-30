

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LinkWebhookEventEventZero(enum.StrEnum):
    LINK_CREATED = "link.created"

    def visit(self, link_created: typing.Callable[[], T_Result]) -> T_Result:
        if self is LinkWebhookEventEventZero.LINK_CREATED:
            return link_created()
