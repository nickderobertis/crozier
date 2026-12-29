

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_insurance_open_finance_billing_purpose import AeInsuranceOpenFinanceBillingPurpose


class AeInsuranceOpenFinanceBilling(UniversalBaseModel):
    """
    Billing parameters specified by the TPP
    """

    is_large_corporate: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsLargeCorporate"),
        pydantic.Field(alias="IsLargeCorporate", description="Customer has more than 100 million AED turnover"),
    ] = None
    """
    Customer has more than 100 million AED turnover
    """

    purpose: typing_extensions.Annotated[
        AeInsuranceOpenFinanceBillingPurpose,
        FieldMetadata(alias="Purpose"),
        pydantic.Field(alias="Purpose", description="Purpose of data sharing request"),
    ]
    """
    Purpose of data sharing request
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
