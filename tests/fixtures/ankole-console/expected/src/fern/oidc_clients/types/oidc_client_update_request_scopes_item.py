

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class OidcClientUpdateRequestScopesItem(enum.StrEnum):
    OPENID = "openid"
    PROFILE = "profile"
    EMAIL = "email"
    OFFLINE_ACCESS = "offline_access"
    AI_GATEWAY_WRITE = "ai_gateway.write"

    def visit(
        self,
        openid: typing.Callable[[], T_Result],
        profile: typing.Callable[[], T_Result],
        email: typing.Callable[[], T_Result],
        offline_access: typing.Callable[[], T_Result],
        ai_gateway_write: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OidcClientUpdateRequestScopesItem.OPENID:
            return openid()
        if self is OidcClientUpdateRequestScopesItem.PROFILE:
            return profile()
        if self is OidcClientUpdateRequestScopesItem.EMAIL:
            return email()
        if self is OidcClientUpdateRequestScopesItem.OFFLINE_ACCESS:
            return offline_access()
        if self is OidcClientUpdateRequestScopesItem.AI_GATEWAY_WRITE:
            return ai_gateway_write()
