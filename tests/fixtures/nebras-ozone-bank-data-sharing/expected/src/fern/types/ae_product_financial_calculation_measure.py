

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_active_or_historic_currency_and_amount0 import AeActiveOrHistoricCurrencyAndAmount0
from .ae_product_financial_calculation_measure_application_frequency import (
    AeProductFinancialCalculationMeasureApplicationFrequency,
)
from .ae_product_financial_calculation_measure_interest_calculation_method import (
    AeProductFinancialCalculationMeasureInterestCalculationMethod,
)
from .ae_product_financial_calculation_measure_maximum_charge_amount import (
    AeProductFinancialCalculationMeasureMaximumChargeAmount,
)


class AeProductFinancialCalculationMeasure(UniversalBaseModel):
    amount: typing_extensions.Annotated[
        typing.Optional[AeActiveOrHistoricCurrencyAndAmount0],
        FieldMetadata(alias="Amount"),
        pydantic.Field(alias="Amount"),
    ] = None
    rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="Rate"),
        pydantic.Field(
            alias="Rate",
            description="Specifies the percentage rate applied when the charge is calculated as a percentage rather than as a fixed monetary amount.",
        ),
    ] = None
    """
    Specifies the percentage rate applied when the charge is calculated as a percentage rather than as a fixed monetary amount.
    """

    application_frequency: typing_extensions.Annotated[
        typing.Optional[AeProductFinancialCalculationMeasureApplicationFrequency],
        FieldMetadata(alias="ApplicationFrequency"),
        pydantic.Field(
            alias="ApplicationFrequency",
            description="Frequency at which reward, interest, or profit is applied, such as monthly or quarterly,  including Islamic profit distribution",
        ),
    ] = None
    """
    Frequency at which reward, interest, or profit is applied, such as monthly or quarterly,  including Islamic profit distribution
    """

    interest_calculation_method: typing_extensions.Annotated[
        typing.Optional[AeProductFinancialCalculationMeasureInterestCalculationMethod],
        FieldMetadata(alias="InterestCalculationMethod"),
        pydantic.Field(
            alias="InterestCalculationMethod",
            description="Method used to calculate interest or profit, such as based on principal or drawdown, including  Islamic calculation methods",
        ),
    ] = None
    """
    Method used to calculate interest or profit, such as based on principal or drawdown, including  Islamic calculation methods
    """

    maximum_charge_amount: typing_extensions.Annotated[
        typing.Optional[AeProductFinancialCalculationMeasureMaximumChargeAmount],
        FieldMetadata(alias="MaximumChargeAmount"),
        pydantic.Field(
            alias="MaximumChargeAmount",
            description="Defines the maximum monetary amount that can be applied when a percentage-based charge calculation would otherwise exceed this limit.",
        ),
    ] = None
    """
    Defines the maximum monetary amount that can be applied when a percentage-based charge calculation would otherwise exceed this limit.
    """

    basis: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Basis"),
        pydantic.Field(
            alias="Basis", description="Confirmation of what the charge is based on and calculated against."
        ),
    ] = None
    """
    Confirmation of what the charge is based on and calculated against.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
