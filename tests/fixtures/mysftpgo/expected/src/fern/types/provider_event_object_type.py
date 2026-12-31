

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProviderEventObjectType(enum.StrEnum):
    USER = "user"
    ADMIN = "admin"
    API_KEY = "api_key"
    SHARE = "share"

    def visit(
        self,
        user: typing.Callable[[], T_Result],
        admin: typing.Callable[[], T_Result],
        api_key: typing.Callable[[], T_Result],
        share: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProviderEventObjectType.USER:
            return user()
        if self is ProviderEventObjectType.ADMIN:
            return admin()
        if self is ProviderEventObjectType.API_KEY:
            return api_key()
        if self is ProviderEventObjectType.SHARE:
            return share()
