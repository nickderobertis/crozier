

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetV2PayrollIntegrationsCodesIdFindEmployeeRequestIntegration(enum.StrEnum):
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
        if self is GetV2PayrollIntegrationsCodesIdFindEmployeeRequestIntegration.A3INNUVA:
            return a3innuva()
        if self is GetV2PayrollIntegrationsCodesIdFindEmployeeRequestIntegration.A3NOM:
            return a3nom()
        if self is GetV2PayrollIntegrationsCodesIdFindEmployeeRequestIntegration.SILAE:
            return silae()
        if self is GetV2PayrollIntegrationsCodesIdFindEmployeeRequestIntegration.DATEV:
            return datev()
        if self is GetV2PayrollIntegrationsCodesIdFindEmployeeRequestIntegration.ZUCCHETI:
            return zuccheti()
        if self is GetV2PayrollIntegrationsCodesIdFindEmployeeRequestIntegration.KOMBO:
            return kombo()
        if self is GetV2PayrollIntegrationsCodesIdFindEmployeeRequestIntegration.PARIEH:
            return parieh()
