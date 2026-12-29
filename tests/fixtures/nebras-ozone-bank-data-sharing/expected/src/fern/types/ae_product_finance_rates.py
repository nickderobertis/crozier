

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_duration import AeDuration
from .ae_product_application_frequency import AeProductApplicationFrequency
from .ae_product_calculation_frequency import AeProductCalculationFrequency
from .ae_product_conditions import AeProductConditions
from .ae_product_finance_rate_properties_additional_information_item import (
    AeProductFinanceRatePropertiesAdditionalInformationItem,
)
from .ae_product_finance_rate_properties_annual_percentage_rate import (
    AeProductFinanceRatePropertiesAnnualPercentageRate,
)
from .ae_product_finance_rate_properties_tiers_item import AeProductFinanceRatePropertiesTiersItem
from .ae_product_hybrid_interest_rate_properties_fixed_rate import AeProductHybridInterestRatePropertiesFixedRate
from .ae_product_hybrid_interest_rate_properties_variable_rate import AeProductHybridInterestRatePropertiesVariableRate
from .ae_product_hybrid_profit_rate_properties_fixed_rate import AeProductHybridProfitRatePropertiesFixedRate
from .ae_product_hybrid_profit_rate_properties_variable_rate import AeProductHybridProfitRatePropertiesVariableRate
from .ae_product_interest_calculation_method import AeProductInterestCalculationMethod


class AeProductFinanceRates_FixedInterest(UniversalBaseModel):
    rate_type: typing_extensions.Annotated[
        typing.Literal["FixedInterest"], FieldMetadata(alias="RateType"), pydantic.Field(alias="RateType")
    ] = "FixedInterest"
    description: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Description"), pydantic.Field(alias="Description")
    ] = None
    rate: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="Rate"), pydantic.Field(alias="Rate")
    ] = None
    fixed_rate_end_date: typing_extensions.Annotated[
        typing.Optional[dt.date], FieldMetadata(alias="FixedRateEndDate"), pydantic.Field(alias="FixedRateEndDate")
    ] = None
    calculation_frequency: typing_extensions.Annotated[
        typing.Optional[AeProductCalculationFrequency],
        FieldMetadata(alias="CalculationFrequency"),
        pydantic.Field(alias="CalculationFrequency"),
    ] = None
    application_frequency: typing_extensions.Annotated[
        typing.Optional[AeProductApplicationFrequency],
        FieldMetadata(alias="ApplicationFrequency"),
        pydantic.Field(alias="ApplicationFrequency"),
    ] = None
    interest_calculation_method: typing_extensions.Annotated[
        typing.Optional[AeProductInterestCalculationMethod],
        FieldMetadata(alias="InterestCalculationMethod"),
        pydantic.Field(alias="InterestCalculationMethod"),
    ] = None
    annual_percentage_rate: typing_extensions.Annotated[
        typing.Optional[AeProductFinanceRatePropertiesAnnualPercentageRate],
        FieldMetadata(alias="AnnualPercentageRate"),
        pydantic.Field(alias="AnnualPercentageRate"),
    ] = None
    tiers: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductFinanceRatePropertiesTiersItem]],
        FieldMetadata(alias="Tiers"),
        pydantic.Field(alias="Tiers"),
    ] = None
    conditions: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductConditions]],
        FieldMetadata(alias="Conditions"),
        pydantic.Field(alias="Conditions"),
    ] = None
    notes: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Notes"), pydantic.Field(alias="Notes")
    ] = None
    additional_information: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductFinanceRatePropertiesAdditionalInformationItem]],
        FieldMetadata(alias="AdditionalInformation"),
        pydantic.Field(alias="AdditionalInformation"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AeProductFinanceRates_FixedProfit(UniversalBaseModel):
    rate_type: typing_extensions.Annotated[
        typing.Literal["FixedProfit"], FieldMetadata(alias="RateType"), pydantic.Field(alias="RateType")
    ] = "FixedProfit"
    description: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Description"), pydantic.Field(alias="Description")
    ] = None
    rate: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="Rate"), pydantic.Field(alias="Rate")
    ] = None
    fixed_rate_end_date: typing_extensions.Annotated[
        typing.Optional[dt.date], FieldMetadata(alias="FixedRateEndDate"), pydantic.Field(alias="FixedRateEndDate")
    ] = None
    calculation_frequency: typing_extensions.Annotated[
        typing.Optional[AeProductCalculationFrequency],
        FieldMetadata(alias="CalculationFrequency"),
        pydantic.Field(alias="CalculationFrequency"),
    ] = None
    application_frequency: typing_extensions.Annotated[
        typing.Optional[AeProductApplicationFrequency],
        FieldMetadata(alias="ApplicationFrequency"),
        pydantic.Field(alias="ApplicationFrequency"),
    ] = None
    profit_calculation_method: typing_extensions.Annotated[
        typing.Optional[AeProductInterestCalculationMethod],
        FieldMetadata(alias="ProfitCalculationMethod"),
        pydantic.Field(alias="ProfitCalculationMethod"),
    ] = None
    annual_percentage_rate: typing_extensions.Annotated[
        typing.Optional[AeProductFinanceRatePropertiesAnnualPercentageRate],
        FieldMetadata(alias="AnnualPercentageRate"),
        pydantic.Field(alias="AnnualPercentageRate"),
    ] = None
    tiers: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductFinanceRatePropertiesTiersItem]],
        FieldMetadata(alias="Tiers"),
        pydantic.Field(alias="Tiers"),
    ] = None
    conditions: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductConditions]],
        FieldMetadata(alias="Conditions"),
        pydantic.Field(alias="Conditions"),
    ] = None
    notes: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Notes"), pydantic.Field(alias="Notes")
    ] = None
    additional_information: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductFinanceRatePropertiesAdditionalInformationItem]],
        FieldMetadata(alias="AdditionalInformation"),
        pydantic.Field(alias="AdditionalInformation"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AeProductFinanceRates_VariableInterest(UniversalBaseModel):
    rate_type: typing_extensions.Annotated[
        typing.Literal["VariableInterest"], FieldMetadata(alias="RateType"), pydantic.Field(alias="RateType")
    ] = "VariableInterest"
    description: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Description"), pydantic.Field(alias="Description")
    ] = None
    rate: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="Rate"), pydantic.Field(alias="Rate")
    ] = None
    bench_mark: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="BenchMark"), pydantic.Field(alias="BenchMark")
    ] = None
    bench_mark_rate: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="BenchMarkRate"), pydantic.Field(alias="BenchMarkRate")
    ] = None
    margin: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="Margin"), pydantic.Field(alias="Margin")
    ] = None
    rate_review_frequency: typing_extensions.Annotated[
        typing.Optional[AeDuration],
        FieldMetadata(alias="RateReviewFrequency"),
        pydantic.Field(alias="RateReviewFrequency"),
    ] = None
    rate_review_next_date: typing_extensions.Annotated[
        typing.Optional[dt.date], FieldMetadata(alias="RateReviewNextDate"), pydantic.Field(alias="RateReviewNextDate")
    ] = None
    calculation_frequency: typing_extensions.Annotated[
        typing.Optional[AeProductCalculationFrequency],
        FieldMetadata(alias="CalculationFrequency"),
        pydantic.Field(alias="CalculationFrequency"),
    ] = None
    application_frequency: typing_extensions.Annotated[
        typing.Optional[AeProductApplicationFrequency],
        FieldMetadata(alias="ApplicationFrequency"),
        pydantic.Field(alias="ApplicationFrequency"),
    ] = None
    interest_calculation_method: typing_extensions.Annotated[
        typing.Optional[AeProductInterestCalculationMethod],
        FieldMetadata(alias="InterestCalculationMethod"),
        pydantic.Field(alias="InterestCalculationMethod"),
    ] = None
    annual_percentage_rate: typing_extensions.Annotated[
        typing.Optional[AeProductFinanceRatePropertiesAnnualPercentageRate],
        FieldMetadata(alias="AnnualPercentageRate"),
        pydantic.Field(alias="AnnualPercentageRate"),
    ] = None
    tiers: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductFinanceRatePropertiesTiersItem]],
        FieldMetadata(alias="Tiers"),
        pydantic.Field(alias="Tiers"),
    ] = None
    conditions: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductConditions]],
        FieldMetadata(alias="Conditions"),
        pydantic.Field(alias="Conditions"),
    ] = None
    notes: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Notes"), pydantic.Field(alias="Notes")
    ] = None
    additional_information: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductFinanceRatePropertiesAdditionalInformationItem]],
        FieldMetadata(alias="AdditionalInformation"),
        pydantic.Field(alias="AdditionalInformation"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AeProductFinanceRates_VariableProfit(UniversalBaseModel):
    rate_type: typing_extensions.Annotated[
        typing.Literal["VariableProfit"], FieldMetadata(alias="RateType"), pydantic.Field(alias="RateType")
    ] = "VariableProfit"
    description: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Description"), pydantic.Field(alias="Description")
    ] = None
    rate: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="Rate"), pydantic.Field(alias="Rate")
    ] = None
    bench_mark: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="BenchMark"), pydantic.Field(alias="BenchMark")
    ] = None
    bench_mark_rate: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="BenchMarkRate"), pydantic.Field(alias="BenchMarkRate")
    ] = None
    margin: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="Margin"), pydantic.Field(alias="Margin")
    ] = None
    rate_review_frequency: typing_extensions.Annotated[
        typing.Optional[AeDuration],
        FieldMetadata(alias="RateReviewFrequency"),
        pydantic.Field(alias="RateReviewFrequency"),
    ] = None
    rate_review_next_date: typing_extensions.Annotated[
        typing.Optional[dt.date], FieldMetadata(alias="RateReviewNextDate"), pydantic.Field(alias="RateReviewNextDate")
    ] = None
    calculation_frequency: typing_extensions.Annotated[
        typing.Optional[AeProductCalculationFrequency],
        FieldMetadata(alias="CalculationFrequency"),
        pydantic.Field(alias="CalculationFrequency"),
    ] = None
    application_frequency: typing_extensions.Annotated[
        typing.Optional[AeProductApplicationFrequency],
        FieldMetadata(alias="ApplicationFrequency"),
        pydantic.Field(alias="ApplicationFrequency"),
    ] = None
    profit_calculation_method: typing_extensions.Annotated[
        typing.Optional[AeProductInterestCalculationMethod],
        FieldMetadata(alias="ProfitCalculationMethod"),
        pydantic.Field(alias="ProfitCalculationMethod"),
    ] = None
    annual_percentage_rate: typing_extensions.Annotated[
        typing.Optional[AeProductFinanceRatePropertiesAnnualPercentageRate],
        FieldMetadata(alias="AnnualPercentageRate"),
        pydantic.Field(alias="AnnualPercentageRate"),
    ] = None
    tiers: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductFinanceRatePropertiesTiersItem]],
        FieldMetadata(alias="Tiers"),
        pydantic.Field(alias="Tiers"),
    ] = None
    conditions: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductConditions]],
        FieldMetadata(alias="Conditions"),
        pydantic.Field(alias="Conditions"),
    ] = None
    notes: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Notes"), pydantic.Field(alias="Notes")
    ] = None
    additional_information: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductFinanceRatePropertiesAdditionalInformationItem]],
        FieldMetadata(alias="AdditionalInformation"),
        pydantic.Field(alias="AdditionalInformation"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AeProductFinanceRates_HybridInterest(UniversalBaseModel):
    rate_type: typing_extensions.Annotated[
        typing.Literal["HybridInterest"], FieldMetadata(alias="RateType"), pydantic.Field(alias="RateType")
    ] = "HybridInterest"
    fixed_rate: typing_extensions.Annotated[
        typing.Optional[AeProductHybridInterestRatePropertiesFixedRate],
        FieldMetadata(alias="FixedRate"),
        pydantic.Field(alias="FixedRate"),
    ] = None
    variable_rate: typing_extensions.Annotated[
        typing.Optional[AeProductHybridInterestRatePropertiesVariableRate],
        FieldMetadata(alias="VariableRate"),
        pydantic.Field(alias="VariableRate"),
    ] = None
    annual_percentage_rate: typing_extensions.Annotated[
        typing.Optional[AeProductFinanceRatePropertiesAnnualPercentageRate],
        FieldMetadata(alias="AnnualPercentageRate"),
        pydantic.Field(alias="AnnualPercentageRate"),
    ] = None
    tiers: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductFinanceRatePropertiesTiersItem]],
        FieldMetadata(alias="Tiers"),
        pydantic.Field(alias="Tiers"),
    ] = None
    conditions: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductConditions]],
        FieldMetadata(alias="Conditions"),
        pydantic.Field(alias="Conditions"),
    ] = None
    notes: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Notes"), pydantic.Field(alias="Notes")
    ] = None
    additional_information: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductFinanceRatePropertiesAdditionalInformationItem]],
        FieldMetadata(alias="AdditionalInformation"),
        pydantic.Field(alias="AdditionalInformation"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AeProductFinanceRates_HybridProfit(UniversalBaseModel):
    rate_type: typing_extensions.Annotated[
        typing.Literal["HybridProfit"], FieldMetadata(alias="RateType"), pydantic.Field(alias="RateType")
    ] = "HybridProfit"
    fixed_rate: typing_extensions.Annotated[
        typing.Optional[AeProductHybridProfitRatePropertiesFixedRate],
        FieldMetadata(alias="FixedRate"),
        pydantic.Field(alias="FixedRate"),
    ] = None
    variable_rate: typing_extensions.Annotated[
        typing.Optional[AeProductHybridProfitRatePropertiesVariableRate],
        FieldMetadata(alias="VariableRate"),
        pydantic.Field(alias="VariableRate"),
    ] = None
    annual_percentage_rate: typing_extensions.Annotated[
        typing.Optional[AeProductFinanceRatePropertiesAnnualPercentageRate],
        FieldMetadata(alias="AnnualPercentageRate"),
        pydantic.Field(alias="AnnualPercentageRate"),
    ] = None
    tiers: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductFinanceRatePropertiesTiersItem]],
        FieldMetadata(alias="Tiers"),
        pydantic.Field(alias="Tiers"),
    ] = None
    conditions: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductConditions]],
        FieldMetadata(alias="Conditions"),
        pydantic.Field(alias="Conditions"),
    ] = None
    notes: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Notes"), pydantic.Field(alias="Notes")
    ] = None
    additional_information: typing_extensions.Annotated[
        typing.Optional[typing.List[AeProductFinanceRatePropertiesAdditionalInformationItem]],
        FieldMetadata(alias="AdditionalInformation"),
        pydantic.Field(alias="AdditionalInformation"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


AeProductFinanceRates = typing_extensions.Annotated[
    typing.Union[
        AeProductFinanceRates_FixedInterest,
        AeProductFinanceRates_FixedProfit,
        AeProductFinanceRates_VariableInterest,
        AeProductFinanceRates_VariableProfit,
        AeProductFinanceRates_HybridInterest,
        AeProductFinanceRates_HybridProfit,
    ],
    pydantic.Field(discriminator="rate_type"),
]
