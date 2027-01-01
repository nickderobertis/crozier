

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FinancialAssistanceDataHousingForm(enum.StrEnum):
    """
    The household's housing form
    """

    NO_HOUSING_OR_INSTITUTION = "NO_HOUSING_OR_INSTITUTION"
    RENTAL = "RENTAL"
    SUBLET = "SUBLET"
    LODGER = "LODGER"
    CONDOMINIUM = "CONDOMINIUM"
    OWNED_HOUSE = "OWNED_HOUSE"
    RENTED_HOUSE = "RENTED_HOUSE"
    LIVING_WITH_PARENTS = "LIVING_WITH_PARENTS"

    def visit(
        self,
        no_housing_or_institution: typing.Callable[[], T_Result],
        rental: typing.Callable[[], T_Result],
        sublet: typing.Callable[[], T_Result],
        lodger: typing.Callable[[], T_Result],
        condominium: typing.Callable[[], T_Result],
        owned_house: typing.Callable[[], T_Result],
        rented_house: typing.Callable[[], T_Result],
        living_with_parents: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FinancialAssistanceDataHousingForm.NO_HOUSING_OR_INSTITUTION:
            return no_housing_or_institution()
        if self is FinancialAssistanceDataHousingForm.RENTAL:
            return rental()
        if self is FinancialAssistanceDataHousingForm.SUBLET:
            return sublet()
        if self is FinancialAssistanceDataHousingForm.LODGER:
            return lodger()
        if self is FinancialAssistanceDataHousingForm.CONDOMINIUM:
            return condominium()
        if self is FinancialAssistanceDataHousingForm.OWNED_HOUSE:
            return owned_house()
        if self is FinancialAssistanceDataHousingForm.RENTED_HOUSE:
            return rented_house()
        if self is FinancialAssistanceDataHousingForm.LIVING_WITH_PARENTS:
            return living_with_parents()
