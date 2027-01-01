

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScbKpiResponseBaseYear(enum.StrEnum):
    """
    KPI base year
    """

    KPI80 = "KPI_80"
    KPI2020 = "KPI_2020"

    def visit(self, kpi80: typing.Callable[[], T_Result], kpi2020: typing.Callable[[], T_Result]) -> T_Result:
        if self is ScbKpiResponseBaseYear.KPI80:
            return kpi80()
        if self is ScbKpiResponseBaseYear.KPI2020:
            return kpi2020()
