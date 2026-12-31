

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetRequestSort(enum.StrEnum):
    ID = "id"
    USER_ID = "userId"
    VAULT_ACCOUNT_ID = "vaultAccountId"
    CREATED_AT = "createdAt"
    FEE_LEVEL = "feeLevel"
    APP_URL = "appUrl"
    APP_NAME = "appName"

    def visit(
        self,
        id: typing.Callable[[], T_Result],
        user_id: typing.Callable[[], T_Result],
        vault_account_id: typing.Callable[[], T_Result],
        created_at: typing.Callable[[], T_Result],
        fee_level: typing.Callable[[], T_Result],
        app_url: typing.Callable[[], T_Result],
        app_name: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetRequestSort.ID:
            return id()
        if self is GetRequestSort.USER_ID:
            return user_id()
        if self is GetRequestSort.VAULT_ACCOUNT_ID:
            return vault_account_id()
        if self is GetRequestSort.CREATED_AT:
            return created_at()
        if self is GetRequestSort.FEE_LEVEL:
            return fee_level()
        if self is GetRequestSort.APP_URL:
            return app_url()
        if self is GetRequestSort.APP_NAME:
            return app_name()
