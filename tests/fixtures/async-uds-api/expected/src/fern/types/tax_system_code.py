

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TaxSystemCode(enum.StrEnum):
    """
    Tax system codes:  `OSN` - General taxation system,  `USN_INCOME` - Simplified (USN, income),  `USN_INCOME_EXPENSES` - Simplified (USN, income minus expenses),  `ENVD` - A single tax on imputed income (ENVD),  `ESN` - Unified agricultural tax (ESN), `PSN` - Patent tax system.
    """

    OSN = "OSN"
    USN_INCOME = "USN_INCOME"
    USN_INCOME_EXPENSES = "USN_INCOME_EXPENSES"
    ENVD = "ENVD"
    ESN = "ESN"
    PSN = "PSN"

    def visit(
        self,
        osn: typing.Callable[[], T_Result],
        usn_income: typing.Callable[[], T_Result],
        usn_income_expenses: typing.Callable[[], T_Result],
        envd: typing.Callable[[], T_Result],
        esn: typing.Callable[[], T_Result],
        psn: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TaxSystemCode.OSN:
            return osn()
        if self is TaxSystemCode.USN_INCOME:
            return usn_income()
        if self is TaxSystemCode.USN_INCOME_EXPENSES:
            return usn_income_expenses()
        if self is TaxSystemCode.ENVD:
            return envd()
        if self is TaxSystemCode.ESN:
            return esn()
        if self is TaxSystemCode.PSN:
            return psn()
