

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PartnerTaxType(enum.StrEnum):
    EMPTY = ""
    FOREIGN = "FOREIGN"
    HAS_TAX_NUMBER = "HAS_TAX_NUMBER"
    NO_TAX_NUMBER = "NO_TAX_NUMBER"

    def visit(
        self,
        empty: typing.Callable[[], T_Result],
        foreign: typing.Callable[[], T_Result],
        has_tax_number: typing.Callable[[], T_Result],
        no_tax_number: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PartnerTaxType.EMPTY:
            return empty()
        if self is PartnerTaxType.FOREIGN:
            return foreign()
        if self is PartnerTaxType.HAS_TAX_NUMBER:
            return has_tax_number()
        if self is PartnerTaxType.NO_TAX_NUMBER:
            return no_tax_number()
