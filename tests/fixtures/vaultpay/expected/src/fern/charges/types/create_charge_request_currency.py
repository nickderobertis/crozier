

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateChargeRequestCurrency(enum.StrEnum):
    """
    Three-letter ISO 4217 currency code
    """

    USD = "USD"
    EUR = "EUR"
    GBP = "GBP"
    CAD = "CAD"
    AUD = "AUD"
    JPY = "JPY"
    CHF = "CHF"
    SGD = "SGD"

    def visit(
        self,
        usd: typing.Callable[[], T_Result],
        eur: typing.Callable[[], T_Result],
        gbp: typing.Callable[[], T_Result],
        cad: typing.Callable[[], T_Result],
        aud: typing.Callable[[], T_Result],
        jpy: typing.Callable[[], T_Result],
        chf: typing.Callable[[], T_Result],
        sgd: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateChargeRequestCurrency.USD:
            return usd()
        if self is CreateChargeRequestCurrency.EUR:
            return eur()
        if self is CreateChargeRequestCurrency.GBP:
            return gbp()
        if self is CreateChargeRequestCurrency.CAD:
            return cad()
        if self is CreateChargeRequestCurrency.AUD:
            return aud()
        if self is CreateChargeRequestCurrency.JPY:
            return jpy()
        if self is CreateChargeRequestCurrency.CHF:
            return chf()
        if self is CreateChargeRequestCurrency.SGD:
            return sgd()
