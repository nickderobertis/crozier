

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .active_or_historic_currency_code1 import ActiveOrHistoricCurrencyCode1
from .ae_active_currency_and_amount_simple_type import AeActiveCurrencyAndAmountSimpleType


class ObActiveOrHistoricCurrencyAndAmount6(UniversalBaseModel):
    """
    Transaction charges to be paid by the charge bearer.
    """

    amount: AeActiveCurrencyAndAmountSimpleType
    currency: ActiveOrHistoricCurrencyCode1
    charge_included: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="chargeIncluded"),
        pydantic.Field(
            alias="chargeIncluded",
            description="If true then the value in the Amount has the ChargeAmount deducted from it",
        ),
    ] = None
    """
    If true then the value in the Amount has the ChargeAmount deducted from it
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
