

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class OidcClientCreateRequestType(enum.StrEnum):
    PUBLIC = "public"
    CONFIDENTIAL = "confidential"

    def visit(self, public: typing.Callable[[], T_Result], confidential: typing.Callable[[], T_Result]) -> T_Result:
        if self is OidcClientCreateRequestType.PUBLIC:
            return public()
        if self is OidcClientCreateRequestType.CONFIDENTIAL:
            return confidential()
