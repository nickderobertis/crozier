

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_account_access_open_finance_billing_post_purpose import AeAccountAccessOpenFinanceBillingPostPurpose
from .ae_account_access_open_finance_billing_post_user_type import AeAccountAccessOpenFinanceBillingPostUserType


class AeAccountAccessOpenFinanceBillingPost(UniversalBaseModel):
    """
    Billing parameters specified by the TPP
    """

    user_type: typing_extensions.Annotated[
        AeAccountAccessOpenFinanceBillingPostUserType,
        FieldMetadata(alias="UserType"),
        pydantic.Field(alias="UserType", description="Type of Customer"),
    ]
    """
    Type of Customer
    """

    purpose: typing_extensions.Annotated[
        AeAccountAccessOpenFinanceBillingPostPurpose,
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
