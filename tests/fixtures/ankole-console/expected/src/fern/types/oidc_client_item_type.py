

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OidcClientItemType(enum.StrEnum):
    PUBLIC = "public"
    CONFIDENTIAL = "confidential"

    def visit(self, public: typing.Callable[[], T_Result], confidential: typing.Callable[[], T_Result]) -> T_Result:
        if self is OidcClientItemType.PUBLIC:
            return public()
        if self is OidcClientItemType.CONFIDENTIAL:
            return confidential()
