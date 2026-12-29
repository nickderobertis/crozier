

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InvoiceCurrency(enum.StrEnum):
    NOK = "NOK"
    SEK = "SEK"
    DKK = "DKK"
    GBP = "GBP"
    USD = "USD"

    def visit(
        self,
        nok: typing.Callable[[], T_Result],
        sek: typing.Callable[[], T_Result],
        dkk: typing.Callable[[], T_Result],
        gbp: typing.Callable[[], T_Result],
        usd: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InvoiceCurrency.NOK:
            return nok()
        if self is InvoiceCurrency.SEK:
            return sek()
        if self is InvoiceCurrency.DKK:
            return dkk()
        if self is InvoiceCurrency.GBP:
            return gbp()
        if self is InvoiceCurrency.USD:
            return usd()
