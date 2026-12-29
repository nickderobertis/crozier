

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_active_or_historic_currency_and_amount0 import AeActiveOrHistoricCurrencyAndAmount0


class AeProductFinanceRatePropertiesTiersItemBalanceTierDetailsItem(UniversalBaseModel):
    minimum_tier_value: typing_extensions.Annotated[
        typing.Optional[AeActiveOrHistoricCurrencyAndAmount0],
        FieldMetadata(alias="MinimumTierValue"),
        pydantic.Field(alias="MinimumTierValue"),
    ] = None
    maximum_tier_value: typing_extensions.Annotated[
        typing.Optional[AeActiveOrHistoricCurrencyAndAmount0],
        FieldMetadata(alias="MaximumTierValue"),
        pydantic.Field(alias="MaximumTierValue"),
    ] = None
    tier_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="TierRate"),
        pydantic.Field(alias="TierRate", description="The tier rate."),
    ] = None
    """
    The tier rate.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
