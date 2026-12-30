

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_insurance_open_finance_billing_post_purpose import AeInsuranceOpenFinanceBillingPostPurpose


class AeInsuranceOpenFinanceBillingPost(UniversalBaseModel):
    """
    Billing parameters specified by the TPP
    """

    purpose: typing_extensions.Annotated[
        AeInsuranceOpenFinanceBillingPostPurpose,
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
