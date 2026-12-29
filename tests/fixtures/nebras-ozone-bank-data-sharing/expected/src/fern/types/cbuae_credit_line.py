

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cbuae_credit_line_credit_type import CbuaeCreditLineCreditType
from .ob_active_or_historic_currency_and_amount8 import ObActiveOrHistoricCurrencyAndAmount8


class CbuaeCreditLine(UniversalBaseModel):
    """
    Set of elements used to provide details on the credit line.
    """

    included: bool = pydantic.Field()
    """
    Boolean flag to Indicate whether or not a credit line is included in the balance of the account.
    """

    credit_type: typing_extensions.Annotated[
        CbuaeCreditLineCreditType,
        FieldMetadata(alias="creditType"),
        pydantic.Field(
            alias="creditType",
            description="Type of credit line provided to the account. The enumerations values are defined as follows.\n\n- Available: The amount of credit limit available to the account holder\n- Credit: The amount of a credit limit that has been agreed with the account holder\n- Emergency: The amount of an arranged lending limit that can be borrowed on top of pre-agreed lending, that has been agreed with the account holder\n- Pre-Agreed: The amount of an arranged lending limit that has been agreed with the account holder\n- Temporary: The amount of a temporary lending limit that has been agreed with the account holder",
        ),
    ]
    """
    Type of credit line provided to the account. The enumerations values are defined as follows.
    
    - Available: The amount of credit limit available to the account holder
    - Credit: The amount of a credit limit that has been agreed with the account holder
    - Emergency: The amount of an arranged lending limit that can be borrowed on top of pre-agreed lending, that has been agreed with the account holder
    - Pre-Agreed: The amount of an arranged lending limit that has been agreed with the account holder
    - Temporary: The amount of a temporary lending limit that has been agreed with the account holder
    """

    amount: ObActiveOrHistoricCurrencyAndAmount8

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
