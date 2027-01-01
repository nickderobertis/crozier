

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .norm_expense_row import NormExpenseRow
from .norm_income_row import NormIncomeRow
from .norm_person_row import NormPersonRow


class CalculationDraft(UniversalBaseModel):
    """
    The full draft calculation — header, the three sections (persons, incomes, expenses) and the section sums.
    """

    errand_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="errandId"),
        pydantic.Field(alias="errandId", description="The errand id"),
    ] = None
    """
    The errand id
    """

    application_month: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="applicationMonth"),
        pydantic.Field(alias="applicationMonth", description="The application month (ISO yyyy-MM)"),
    ] = None
    """
    The application month (ISO yyyy-MM)
    """

    norm_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="normId"),
        pydantic.Field(alias="normId", description="The selected norm id"),
    ] = None
    """
    The selected norm id
    """

    norm_type: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="normType"),
        pydantic.Field(alias="normType", description="The selected norm types"),
    ] = None
    """
    The selected norm types
    """

    calculation_from_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="calculationFromDate"),
        pydantic.Field(alias="calculationFromDate", description="The start date of the calculation period"),
    ] = None
    """
    The start date of the calculation period
    """

    calculation_to_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="calculationToDate"),
        pydantic.Field(alias="calculationToDate", description="The end date of the calculation period"),
    ] = None
    """
    The end date of the calculation period
    """

    calculation_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="calculationDate"),
        pydantic.Field(alias="calculationDate", description="The date the calculation is performed"),
    ] = None
    """
    The date the calculation is performed
    """

    has_custom_household_size: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasCustomHouseholdSize"),
        pydantic.Field(
            alias="hasCustomHouseholdSize", description="Whether the household size has been overridden by a caseworker"
        ),
    ] = None
    """
    Whether the household size has been overridden by a caseworker
    """

    household_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="householdSize"),
        pydantic.Field(alias="householdSize", description="The household size used for the norm"),
    ] = None
    """
    The household size used for the norm
    """

    persons: typing.Optional[typing.List[NormPersonRow]] = pydantic.Field(default=None)
    """
    The person rows (persons)
    """

    incomes: typing.Optional[typing.List[NormIncomeRow]] = pydantic.Field(default=None)
    """
    The income rows (incomes)
    """

    expenses: typing.Optional[typing.List[NormExpenseRow]] = pydantic.Field(default=None)
    """
    The expense rows (expenses)
    """

    special_expenses: typing_extensions.Annotated[
        typing.Optional[typing.List[NormExpenseRow]],
        FieldMetadata(alias="specialExpenses"),
        pydantic.Field(alias="specialExpenses", description="The special expense rows"),
    ] = None
    """
    The special expense rows
    """

    income_sum: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="incomeSum"),
        pydantic.Field(alias="incomeSum", description="The sum of the effective income amounts"),
    ] = None
    """
    The sum of the effective income amounts
    """

    expense_sum: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="expenseSum"),
        pydantic.Field(alias="expenseSum", description="The sum of the effective expense amounts"),
    ] = None
    """
    The sum of the effective expense amounts
    """

    special_expense_sum: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="specialExpenseSum"),
        pydantic.Field(alias="specialExpenseSum", description="The sum of the effective special expense amounts"),
    ] = None
    """
    The sum of the effective special expense amounts
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the draft was created
    """

    updated: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the draft was last updated
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
