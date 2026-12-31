

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CheckTaxNumberMessage(enum.StrEnum):
    EXTERNAL_NAV_SERVICE_UNREACHABLE = "external_nav_service_unreachable"
    INVALID_TAX_NUMBER = "invalid_tax_number"
    NO_ONLINE_SZAMLA_SETTINGS = "no_online_szamla_settings"
    NON_EXIST_TAX_NUMBER = "non_exist_tax_number"
    VALIDATION_OK = "validation_ok"

    def visit(
        self,
        external_nav_service_unreachable: typing.Callable[[], T_Result],
        invalid_tax_number: typing.Callable[[], T_Result],
        no_online_szamla_settings: typing.Callable[[], T_Result],
        non_exist_tax_number: typing.Callable[[], T_Result],
        validation_ok: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CheckTaxNumberMessage.EXTERNAL_NAV_SERVICE_UNREACHABLE:
            return external_nav_service_unreachable()
        if self is CheckTaxNumberMessage.INVALID_TAX_NUMBER:
            return invalid_tax_number()
        if self is CheckTaxNumberMessage.NO_ONLINE_SZAMLA_SETTINGS:
            return no_online_szamla_settings()
        if self is CheckTaxNumberMessage.NON_EXIST_TAX_NUMBER:
            return non_exist_tax_number()
        if self is CheckTaxNumberMessage.VALIDATION_OK:
            return validation_ok()
