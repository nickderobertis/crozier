

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateVectorStoreRequestExpiresAfterAnchor(enum.StrEnum):
    """
    Anchor timestamp after which the expiration policy applies. Supported anchors: `last_active_at`.
    """

    LAST_ACTIVE_AT = "last_active_at"

    def visit(self, last_active_at: typing.Callable[[], T_Result]) -> T_Result:
        if self is UpdateVectorStoreRequestExpiresAfterAnchor.LAST_ACTIVE_AT:
            return last_active_at()
