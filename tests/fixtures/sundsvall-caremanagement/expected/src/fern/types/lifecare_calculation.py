

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .lifecare_calculation_expense import LifecareCalculationExpense
from .lifecare_calculation_income import LifecareCalculationIncome
from .lifecare_calculation_person import LifecareCalculationPerson


class LifecareCalculation(UniversalBaseModel):
    """
    A Lifecare calculation, full breakdown.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Lifecare calculation id
    """

    norm: typing.Optional[str] = pydantic.Field(default=None)
    """
    The norm the calculation is based on
    """

    from_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fromDate"),
        pydantic.Field(alias="fromDate", description="The start date of the calculation period"),
    ] = None
    """
    The start date of the calculation period
    """

    to_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="toDate"),
        pydantic.Field(alias="toDate", description="The end date of the calculation period"),
    ] = None
    """
    The end date of the calculation period
    """

    income_sum: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="incomeSum"),
        pydantic.Field(alias="incomeSum", description="The sum of all incomes"),
    ] = None
    """
    The sum of all incomes
    """

    expense_sum: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="expenseSum"),
        pydantic.Field(alias="expenseSum", description="The sum of all regular expenses"),
    ] = None
    """
    The sum of all regular expenses
    """

    special_expense_sum: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="specialExpenseSum"),
        pydantic.Field(alias="specialExpenseSum", description="The sum of all special expenses"),
    ] = None
    """
    The sum of all special expenses
    """

    norm_sum: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="normSum"),
        pydantic.Field(alias="normSum", description="The sum of the norm"),
    ] = None
    """
    The sum of the norm
    """

    common_household_cost: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="commonHouseholdCost"),
        pydantic.Field(alias="commonHouseholdCost", description="The common household cost"),
    ] = None
    """
    The common household cost
    """

    family_cost: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="familyCost"),
        pydantic.Field(alias="familyCost", description="The family cost"),
    ] = None
    """
    The family cost
    """

    balance: typing.Optional[float] = pydantic.Field(default=None)
    """
    The balance of the calculation
    """

    total_sum: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalSum"),
        pydantic.Field(alias="totalSum", description="The total sum of the calculation"),
    ] = None
    """
    The total sum of the calculation
    """

    is_final: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isFinal"),
        pydantic.Field(alias="isFinal", description="Whether the calculation is final"),
    ] = None
    """
    Whether the calculation is final
    """

    persons: typing.Optional[typing.List[LifecareCalculationPerson]] = None
    incomes: typing.Optional[typing.List[LifecareCalculationIncome]] = None
    expenses: typing.Optional[typing.List[LifecareCalculationExpense]] = None
    special_expenses: typing_extensions.Annotated[
        typing.Optional[typing.List[LifecareCalculationExpense]],
        FieldMetadata(alias="specialExpenses"),
        pydantic.Field(alias="specialExpenses"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
