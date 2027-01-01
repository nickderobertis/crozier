

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV1WorkspacesWsIdFinanceFilterUsersRequestType(enum.StrEnum):
    ALL = "all"
    TRANSACTION_CREATORS = "transaction_creators"
    INVOICE_CREATORS = "invoice_creators"

    def visit(
        self,
        all_: typing.Callable[[], T_Result],
        transaction_creators: typing.Callable[[], T_Result],
        invoice_creators: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiV1WorkspacesWsIdFinanceFilterUsersRequestType.ALL:
            return all_()
        if self is GetApiV1WorkspacesWsIdFinanceFilterUsersRequestType.TRANSACTION_CREATORS:
            return transaction_creators()
        if self is GetApiV1WorkspacesWsIdFinanceFilterUsersRequestType.INVOICE_CREATORS:
            return invoice_creators()
