

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_product_deposit_rates_rate_details_item import AeProductDepositRatesRateDetailsItem
from .ae_product_deposit_rates_rate_type import AeProductDepositRatesRateType


class AeProductDepositRates(UniversalBaseModel):
    rate_type: typing_extensions.Annotated[
        AeProductDepositRatesRateType,
        FieldMetadata(alias="RateType"),
        pydantic.Field(alias="RateType", description="The deposit rate type"),
    ]
    """
    The deposit rate type
    """

    rate_details: typing_extensions.Annotated[
        typing.List[AeProductDepositRatesRateDetailsItem],
        FieldMetadata(alias="RateDetails"),
        pydantic.Field(alias="RateDetails", description="Details of the deposit rates"),
    ]
    """
    Details of the deposit rates
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
