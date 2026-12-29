

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_active_currency_amount import AeActiveCurrencyAmount
from .ae_charge_bearer_type1code import AeChargeBearerType1Code
from .ae_external_payment_charge_type_code import AeExternalPaymentChargeTypeCode


class AeChargesItem(UniversalBaseModel):
    """
    Set of elements used to provide details of a charge for the payment initiation.
    * For Payments, these Charges are on the Debtor.
    """

    charge_bearer: typing_extensions.Annotated[
        AeChargeBearerType1Code, FieldMetadata(alias="ChargeBearer"), pydantic.Field(alias="ChargeBearer")
    ]
    type: typing_extensions.Annotated[
        AeExternalPaymentChargeTypeCode, FieldMetadata(alias="Type"), pydantic.Field(alias="Type")
    ]
    amount: typing_extensions.Annotated[
        AeActiveCurrencyAmount, FieldMetadata(alias="Amount"), pydantic.Field(alias="Amount")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
