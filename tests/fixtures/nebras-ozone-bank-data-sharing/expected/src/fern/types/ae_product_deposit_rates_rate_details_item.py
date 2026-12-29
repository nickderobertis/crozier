

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_duration import AeDuration
from .ae_product_deposit_rates_rate_details_item_annual_rate_range import (
    AeProductDepositRatesRateDetailsItemAnnualRateRange,
)
from .ae_product_deposit_rates_rate_details_item_application_frequency import (
    AeProductDepositRatesRateDetailsItemApplicationFrequency,
)
from .ae_product_deposit_rates_rate_details_item_calculation_frequency import (
    AeProductDepositRatesRateDetailsItemCalculationFrequency,
)
from .ae_product_deposit_rates_rate_details_item_calculation_method import (
    AeProductDepositRatesRateDetailsItemCalculationMethod,
)
from .ae_product_deposit_rates_rate_details_item_rate_category import AeProductDepositRatesRateDetailsItemRateCategory
from .ae_product_deposit_rates_rate_details_item_tier import AeProductDepositRatesRateDetailsItemTier


class AeProductDepositRatesRateDetailsItem(UniversalBaseModel):
    """
    Details of the fixed or variable rates that are available to the customer or is applicable to the customers product.
    """

    rate_category: typing_extensions.Annotated[
        typing.Optional[AeProductDepositRatesRateDetailsItemRateCategory],
        FieldMetadata(alias="RateCategory"),
        pydantic.Field(alias="RateCategory", description="Confirmation what the rate relates to."),
    ] = None
    """
    Confirmation what the rate relates to.
    """

    annual_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="AnnualRate"),
        pydantic.Field(alias="AnnualRate", description="The annual rate applied when a single rate is applicable."),
    ] = None
    """
    The annual rate applied when a single rate is applicable.
    """

    annual_rate_range: typing_extensions.Annotated[
        typing.Optional[AeProductDepositRatesRateDetailsItemAnnualRateRange],
        FieldMetadata(alias="AnnualRateRange"),
        pydantic.Field(alias="AnnualRateRange", description="When a rate range applies"),
    ] = None
    """
    When a rate range applies
    """

    tier: typing_extensions.Annotated[
        typing.Optional[AeProductDepositRatesRateDetailsItemTier],
        FieldMetadata(alias="Tier"),
        pydantic.Field(alias="Tier", description="Applicable when a rate applies to a balance tier or band."),
    ] = None
    """
    Applicable when a rate applies to a balance tier or band.
    """

    term: typing_extensions.Annotated[
        typing.Optional[AeDuration],
        FieldMetadata(alias="Term"),
        pydantic.Field(alias="Term", description="ISO 8601 duration of the fixed rate or the introductory/bonus rate."),
    ] = None
    """
    ISO 8601 duration of the fixed rate or the introductory/bonus rate.
    """

    effective_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="EffectiveDate"),
        pydantic.Field(
            alias="EffectiveDate",
            description="When applicable, the date when the bonus or introductory rate will be expire.",
        ),
    ] = None
    """
    When applicable, the date when the bonus or introductory rate will be expire.
    """

    expiry_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="ExpiryDate"),
        pydantic.Field(
            alias="ExpiryDate",
            description="When applicable, the date when the bonus or introductory rate is effective from.",
        ),
    ] = None
    """
    When applicable, the date when the bonus or introductory rate is effective from.
    """

    calculation_method: typing_extensions.Annotated[
        typing.Optional[AeProductDepositRatesRateDetailsItemCalculationMethod],
        FieldMetadata(alias="CalculationMethod"),
        pydantic.Field(alias="CalculationMethod", description="The balance used to calculate the interest or profit."),
    ] = None
    """
    The balance used to calculate the interest or profit.
    """

    calculation_frequency: typing_extensions.Annotated[
        typing.Optional[AeProductDepositRatesRateDetailsItemCalculationFrequency],
        FieldMetadata(alias="CalculationFrequency"),
        pydantic.Field(alias="CalculationFrequency", description="The frequency the interest or profit is calculated."),
    ] = None
    """
    The frequency the interest or profit is calculated.
    """

    application_frequency: typing_extensions.Annotated[
        typing.Optional[AeProductDepositRatesRateDetailsItemApplicationFrequency],
        FieldMetadata(alias="ApplicationFrequency"),
        pydantic.Field(
            alias="ApplicationFrequency", description="When the interest or profit is applied to the account."
        ),
    ] = None
    """
    When the interest or profit is applied to the account.
    """

    notes: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Notes"),
        pydantic.Field(alias="Notes", description="Additional free-text notes."),
    ] = None
    """
    Additional free-text notes.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
