

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CostCostType(enum.StrEnum):
    """
    The type of cost
    """

    RENT = "RENT"
    ELECTRICITY = "ELECTRICITY"
    HOME_INSURANCE = "HOME_INSURANCE"
    INTERNET = "INTERNET"
    UNEMPLOYMENT_FUND = "UNEMPLOYMENT_FUND"
    UNION_FEE = "UNION_FEE"
    TRAVEL_APPROVED = "TRAVEL_APPROVED"
    TRAVEL_MEDICAL_TRANSPORT = "TRAVEL_MEDICAL_TRANSPORT"
    MEDICAL_CARE = "MEDICAL_CARE"
    MEDICINE = "MEDICINE"
    OTHER = "OTHER"

    def visit(
        self,
        rent: typing.Callable[[], T_Result],
        electricity: typing.Callable[[], T_Result],
        home_insurance: typing.Callable[[], T_Result],
        internet: typing.Callable[[], T_Result],
        unemployment_fund: typing.Callable[[], T_Result],
        union_fee: typing.Callable[[], T_Result],
        travel_approved: typing.Callable[[], T_Result],
        travel_medical_transport: typing.Callable[[], T_Result],
        medical_care: typing.Callable[[], T_Result],
        medicine: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CostCostType.RENT:
            return rent()
        if self is CostCostType.ELECTRICITY:
            return electricity()
        if self is CostCostType.HOME_INSURANCE:
            return home_insurance()
        if self is CostCostType.INTERNET:
            return internet()
        if self is CostCostType.UNEMPLOYMENT_FUND:
            return unemployment_fund()
        if self is CostCostType.UNION_FEE:
            return union_fee()
        if self is CostCostType.TRAVEL_APPROVED:
            return travel_approved()
        if self is CostCostType.TRAVEL_MEDICAL_TRANSPORT:
            return travel_medical_transport()
        if self is CostCostType.MEDICAL_CARE:
            return medical_care()
        if self is CostCostType.MEDICINE:
            return medicine()
        if self is CostCostType.OTHER:
            return other()
