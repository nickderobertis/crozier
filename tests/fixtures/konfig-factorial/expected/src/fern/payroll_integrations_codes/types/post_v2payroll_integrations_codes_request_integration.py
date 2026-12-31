

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostV2PayrollIntegrationsCodesRequestIntegration(enum.StrEnum):
    A3INNUVA = "a3innuva"
    A3NOM = "a3nom"
    SILAE = "silae"
    DATEV = "datev"
    ZUCCHETI = "zuccheti"
    KOMBO = "kombo"
    PARIEH = "parieh"

    def visit(
        self,
        a3innuva: typing.Callable[[], T_Result],
        a3nom: typing.Callable[[], T_Result],
        silae: typing.Callable[[], T_Result],
        datev: typing.Callable[[], T_Result],
        zuccheti: typing.Callable[[], T_Result],
        kombo: typing.Callable[[], T_Result],
        parieh: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostV2PayrollIntegrationsCodesRequestIntegration.A3INNUVA:
            return a3innuva()
        if self is PostV2PayrollIntegrationsCodesRequestIntegration.A3NOM:
            return a3nom()
        if self is PostV2PayrollIntegrationsCodesRequestIntegration.SILAE:
            return silae()
        if self is PostV2PayrollIntegrationsCodesRequestIntegration.DATEV:
            return datev()
        if self is PostV2PayrollIntegrationsCodesRequestIntegration.ZUCCHETI:
            return zuccheti()
        if self is PostV2PayrollIntegrationsCodesRequestIntegration.KOMBO:
            return kombo()
        if self is PostV2PayrollIntegrationsCodesRequestIntegration.PARIEH:
            return parieh()
